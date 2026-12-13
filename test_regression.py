"""저장·입력·표시 회귀 검사. 실제 일정 파일 대신 매번 새 임시 경로를 쓴다."""
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from rich.console import Console

import main
import storage
import schedule

SRC = Path(__file__).resolve().parent
ITEM = dict(id=1, title="원본", type="exam", due_date="2028-02-29",
            priority="high", completed=False)
EXTERNAL = [ITEM, dict(ITEM, id=2, title="추가")]


class RegressionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.file = Path(temp.name) / "schedules.json"
        self.enterContext(patch.object(storage, "DATA_FILE", self.file))
        storage.save_schedules([ITEM])

    def menu(self, *answers, change=None):
        it = iter(answers)

        def respond(prompt):
            nonlocal change
            if change and change[0] in prompt:
                change[1]()
                change = None
            return next(it)
        stream = io.StringIO()
        with redirect_stdout(stream), patch("builtins.input", side_effect=respond):
            status = main.main()
        return status, stream.getvalue()

    def test_delete_wait(self):
        self.menu("3", "1", "9", "y", "0", "y",
                  change=("모두 지우고", lambda: storage.save_schedules(EXTERNAL)))
        self.assertEqual(storage.load_schedules(), EXTERNAL)

    def test_reload_wait(self):
        _, text = self.menu("8", "1", "10", "y", "0", "y",
                            change=("버리고 불러", lambda: storage.save_schedules(EXTERNAL)))
        self.assertIn("추가", text.split("일정을 불러왔습니다.")[-1])

    def test_reload_disappeared(self):
        _, text = self.menu("8", "1", "10", "y", "9", "0", "y",
                            change=("버리고 불러", self.file.unlink))
        self.assertIn("저장 파일이 없습니다", text)
        self.assertNotIn("일정을 불러왔습니다.", text)
        self.assertFalse(self.file.exists())

    def test_reload_corrupted(self):
        _, text = self.menu("8", "1", "10", "y", "4", "0", "y",
                            change=("버리고 불러", lambda: self.file.write_bytes(b"{")))
        self.assertIn("불러오기 오류", text)
        self.assertNotIn("미완료", text.split("불러오기 오류")[-1])
        self.assertEqual(self.file.read_bytes(), b"{")

    def reject(self, raw):
        self.file.write_bytes(raw)
        status, text = self.menu("9", "0")
        self.assertEqual(self.file.read_bytes(), raw)
        self.assertEqual(status, 1)
        self.assertIn("오류", text)

    def test_deep_input(self):
        self.reject(b"[" * 10000 + b"]" * 10000)

    def nested(self):
        return json.dumps([ITEM]).encode()[:-2] + b',"extra":' + b'['*600 + b']'*600 + b'}]'

    def test_deep_snapshot(self):
        self.reject(self.nested())

    def test_deep_reload_preserves_memory(self):
        _, text = self.menu("8", "1", "10", "y", "4", "0", "y",
                            change=("버리고 불러", lambda: self.file.write_bytes(self.nested())))
        self.assertIn("불러오기 오류", text)
        self.assertNotIn("미완료", text.split("불러오기 오류")[-1])
        self.assertEqual(self.file.read_bytes(), self.nested())

    def test_deep_save(self):
        before = self.file.read_bytes()
        extra = []
        for _ in range(1200):
            extra = [extra]
        with self.assertRaises(ValueError):
            storage.save_schedules([dict(ITEM, extra=extra)])
        self.assertEqual(before, self.file.read_bytes())

    def test_duplicate_key(self):
        self.reject(json.dumps([ITEM]).encode().replace(b'"title":', b'"title":"A","title":'))

    def test_duplicate_nested(self):
        self.reject(json.dumps([ITEM]).encode()[:-2] + b',"extra":{"a":1,"a":2}}]')

    def test_add_title(self):
        self.menu("1", "", "  ", "  유효  ", "exam", "2028-02-29", "medium", "9", "0")
        self.assertEqual(storage.load_schedules()[-1]["title"], "  유효  ")

    def test_edit_title(self):
        self.menu("2", "1", "  ", "", "수정", "exam", "2028-02-29", "medium", "9", "0")
        self.assertEqual(storage.load_schedules()[0]["title"], "수정")

    def test_old_titles_and_extra(self):
        old = [dict(ITEM, title="", meta={"notes":[1, "한글", True]}),
               dict(ITEM, id=2, title="   ")]
        storage.save_schedules(old)
        self.menu("9", "0")
        self.assertEqual(storage.load_schedules(), old)
        self.menu("2", "1", "복구", "exam", "2028-02-29", "high", "9", "0")
        self.assertEqual(storage.load_schedules(), [dict(old[0], title="복구"), old[1]])

    def display(self, item, width):
        stream = io.StringIO()
        console = Console(file=stream, width=width, legacy_windows=False, color_system=None)
        with patch.object(schedule, "Console", return_value=console), redirect_stdout(stream):
            schedule.list_schedules([item])
        return stream.getvalue()

    def test_id(self):
        for n,w in [(49,72),(49,88),(100,72)]:
            value = int("1" + "0"*(n-2) + "3")
            self.assertIn(str(value), self.display(dict(ITEM,id=value), w))

    def test_title(self):
        title = "[red] 한글 발표와 소프트웨어 과제 최종 제출 준비"
        self.assertIn(title, self.display(dict(ITEM,title=title,type="assignment"),72))

    def test_regular_table(self):
        self.assertIn("상태", self.display(ITEM,72))
        self.assertNotIn("번호: 1", self.display(ITEM,72))
        self.assertIn("번호: 1", self.display(ITEM,71))

    def test_docs(self):
        md = (SRC / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("보완 브랜치가 병합되기 전", md[md.index("### 9-1."):md.index("### 9-2.")])
        for text in ["python main.py","python -m pip install -r requirements.txt","Rich 14.2.0"]:
            self.assertIn(text,md)

    def test_external_types(self):
        for old, new in [(1, True), (1, 1.0), (False, 0.0), (0.0, -0.0),
                         ([{"n": 0}], [{"n": False}]), (1, 2)]:
            with self.subTest(old=old, new=new):
                storage.save_schedules([dict(ITEM, extra=old)])
                raw = json.dumps([dict(ITEM, extra=new)]).encode()
                _, text = self.menu("9", "0", change=("메뉴를", lambda: self.file.write_bytes(raw)))
                self.assertIn("저장을 중단", text)
                self.assertNotIn("저장되었습니다", text)
                self.assertEqual(self.file.read_bytes(), raw)

    def test_same_data_new_format(self):
        def reformat():
            self.file.write_text(json.dumps([ITEM], sort_keys=True), encoding="utf-8")

        _, text = self.menu("9", "0", change=("메뉴를", reformat))
        self.assertIn("일정이 저장되었습니다", text)

    def test_empty_file_removed(self):
        storage.save_schedules([])
        _, text = self.menu("9", "0", change=("메뉴를", lambda: self.file.unlink(missing_ok=True)))
        self.assertIn("저장을 중단", text)
        self.assertFalse(self.file.exists())

    def test_empty_file_appeared(self):
        self.file.unlink()
        _, text = self.menu("9", "0", change=("메뉴를", lambda: self.file.write_bytes(b"[ ]")))
        self.assertIn("저장을 중단", text)
        self.assertEqual(self.file.read_bytes(), b"[ ]")

    def test_control_characters(self):
        item = dict(ITEM, title="한한한ab\t글\r\n끝\x1b[31m\x07")
        expected = r"한한한ab\t글\r\n끝\x1b[31m\x07"
        for width in (48, 72, 120):
            self.assertIn(expected, self.display(item, width))
        storage.save_schedules([item])
        _, text = self.menu("5", "9", "0")
        self.assertIn(expected, text)
        self.assertEqual(storage.load_schedules(), [item])

    def test_tab_width(self):
        item = dict(ITEM, title="한한한ab\t글", type="assignment", priority="medium")
        text = self.display(item, 72)
        self.assertNotIn("…", text)
        self.assertIn(r"한한한ab\t글", text)
        item["title"] = "A 가가\tBA끝끝가\t가"
        self.assertIn(r"A 가가\tBA끝끝가\t가", self.display(item, 72))

    def test_limited_encoding(self):
        data = io.BytesIO()
        with io.TextIOWrapper(data, encoding="cp949", write_through=True) as stream:
            with redirect_stdout(stream):
                main.show_dday([dict(ITEM, title="시험🌏")])
            self.assertIn(r"시험\U0001f30f", data.getvalue().decode("cp949"))

    def test_two_writers(self):
        # 첫 창이 임시 파일을 교체하기 직전에 두 번째 CLI를 실행한다.
        folder = self.file.parent
        for name in ("main.py", "storage.py", "schedule.py", "deadline.py"):
            shutil.copyfile(SRC / name, folder / name)
        replace = os.replace
        results = []

        def compete(source, dest):
            result = subprocess.run(
                [sys.executable, "-B", "-X", "utf8", "main.py"], cwd=folder,
                input="9\n0\n", capture_output=True, encoding="utf-8", timeout=15
            )
            results.append(result)
            replace(source, dest)

        with patch.object(storage.os, "replace", side_effect=compete):
            self.menu("8", "1", "9", "0")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].returncode, 0, results[0].stderr)
        self.assertIn("저장 잠금", results[0].stdout)
        self.assertNotIn("일정이 저장되었습니다", results[0].stdout)
        self.assertTrue(storage.load_schedules()[0]["completed"])

    def test_retry_after_replace_error(self):
        with patch.object(storage.os, "replace", side_effect=PermissionError("denied")):
            self.menu("8", "1", "9", "0", "y")
        self.assertEqual(storage.load_schedules(), [ITEM])
        self.menu("8", "1", "9", "0")
        self.assertTrue(storage.load_schedules()[0]["completed"])


if __name__ == "__main__":
    unittest.main()
