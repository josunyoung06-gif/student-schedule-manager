"""저장과 입력 경계 검사. 실제 일정 파일은 읽거나 쓰지 않는다."""

import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import main
import schedule
import storage


ITEM = dict(id=1, title="원본", type="exam", due_date="2028-02-29",
            priority="high", completed=False)


class SafetyTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.file = Path(temp.name) / "schedules.json"
        self.enterContext(patch.object(storage, "DATA_FILE", self.file))
        self.output = self.enterContext(redirect_stdout(io.StringIO()))

    def rejected(self, data):
        for existing in (True, False):
            with self.subTest(existing=existing):
                self.file.unlink(missing_ok=True)
                if existing:
                    storage.save_schedules([ITEM])
                    before = self.file.read_bytes()
                with self.assertRaises((ValueError, TypeError)):
                    storage.save_schedules(data)
                self.assertEqual(list(self.file.parent.glob(".schedules-*.tmp")), [])
                if existing:
                    self.assertEqual(self.file.read_bytes(), before)
                    self.assertEqual(storage.read_saved_file(), [ITEM])
                else:
                    self.assertFalse(self.file.exists())

    def test_key_collision(self):
        self.rejected([dict(ITEM, extra={1: "a", "1": "b"})])

    def test_nested_keys(self):
        for key in (1, True, None, 1.25):
            with self.subTest(key=key):
                self.rejected([dict(ITEM, extra=[{"child": {key: 0}}])])
        self.rejected([{**ITEM, 1: "invalid"}])

    def test_tuple(self):
        self.rejected([dict(ITEM, extra={"list": [(1, 2)]})])

    def test_invalid_data(self):
        cycle = []
        cycle.append(cycle)
        for value in [cycle, {"x"}, b"x", "\ud800", {"\udfff": 1}, float("inf")]:
            self.rejected([dict(ITEM, extra=value)])

    def test_json_values(self):
        values = [None, True, 0, 1.0, 0.1, -0.0, 5e-324, 1.7976931348623157e308,
                  {"1": "한글", "true": ["🌏", []]}]
        data = [dict(ITEM, extra=values)]
        storage.save_schedules(data)
        self.assertEqual(json.dumps(storage.read_saved_file()), json.dumps(data))

    def test_id_limit_in_memory(self):
        # 별도 프로세스에서 한도를 고정해 부모의 Python 설정을 그대로 둔다.
        for name in ("main", "schedule", "storage", "deadline"):
            shutil.copy(Path(__file__).with_name(name + ".py"), self.file.parent)
        raw = json.dumps([ITEM]).replace('"id": 1', '"id": ' + "9" * 640)
        self.file.write_bytes(raw.encode())
        before = hashlib.sha256(self.file.read_bytes()).digest()
        result = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-X", "int_max_str_digits=640", "main.py"],
            cwd=self.file.parent, input="1\n신규\nexam\n2028-02-29\nlow\n4\n0\n",
            capture_output=True, encoding="utf-8", timeout=15,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("자릿수", result.stdout)
        self.assertIn("원본", result.stdout)
        self.assertNotIn("등록되었습니다", result.stdout)
        self.assertNotIn("미저장 변경", result.stdout)
        self.assertEqual(hashlib.sha256(self.file.read_bytes()).digest(), before)

    def test_allowed_ids(self):
        for current in (-2, -1, 0, 10**100):
            records = [dict(ITEM, id=current)]
            with patch("builtins.input", side_effect=["등록", "exam", "2028-02-29", "low"]):
                self.assertIs(schedule.add_schedule(records), records)
            self.assertEqual(records[-1]["id"], current + 1)
            storage.save_schedules(records)
            self.assertEqual(storage.load_schedules(), records)

    def number(self, token):
        return json.dumps([dict(ITEM, extra=[{"n": "NUM"}])]).replace('"NUM"', token).encode()

    def test_precision_start(self):
        for token in ("1.00000000000000001", "1e-999", "1e-324", "0.10000000000000001"):
            with self.subTest(token=token):
                data = self.number(token)
                self.file.write_bytes(data)
                with patch("builtins.input", side_effect=["9", "0"]):
                    self.assertEqual(main.main(), 1)
                self.assertEqual(self.file.read_bytes(), data)

    def test_precision_external(self):
        for old, new in [("1.0", "1.00000000000000001"), ("0.0", "1e-999")]:
            with self.subTest(new=new):
                self.file.write_bytes(self.number(old))
                answers = iter(["8", "1", "9", "0", "y"])
                prompts = []

                def respond(prompt):
                    prompts.append(prompt)
                    answer = next(answers)
                    if answer == "9":
                        self.file.write_bytes(self.number(new))
                    return answer

                with patch("builtins.input", side_effect=respond):
                    main.main()
                self.assertEqual(self.file.read_bytes(), self.number(new))
                self.assertIn("미저장 변경", "".join(prompts))

    def test_equivalent_numbers(self):
        for token, value in [("0.10", 0.1), ("2e0", 2.0), ("1.00", 1.0), ("-0", 0)]:
            self.file.write_bytes(self.number(token))
            number = storage.read_saved_file()[0]["extra"][0]["n"]
            self.assertIs(type(number), type(value))
            self.assertEqual(number, value)

    def test_snapshot_failure(self):
        storage.save_schedules([ITEM])
        before = self.file.read_bytes()
        prompts = []
        answers = iter(["8", "1", "9", "0", "y"])

        def respond(prompt):
            prompts.append(prompt)
            return next(answers)

        with patch("main.deepcopy", side_effect=[[dict(ITEM)], RecursionError()]), \
                patch("builtins.input", side_effect=respond):
            main.main()
        self.assertIn("저장 오류", self.output.getvalue())
        self.assertIn("미저장 변경", "".join(prompts))
        self.assertEqual(self.file.read_bytes(), before)

    def test_visible_backslash(self):
        self.assertEqual(schedule.display_title("A\tB"), r"A\tB")
        self.assertEqual(schedule.display_title(r"A\tB"), r"A\\tB")
        self.assertNotEqual(schedule.display_title("A\nB"), schedule.display_title(r"A\nB"))

    def test_interrupted_edit(self):
        for error in (EOFError, KeyboardInterrupt):
            records = [dict(ITEM)]
            answers = ["1", "변경", "assignment", "2027-01-02", error]
            with patch("builtins.input", side_effect=answers), self.assertRaises(error):
                schedule.edit_schedule(records)
            self.assertEqual(records, [ITEM])
