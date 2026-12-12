"""저장과 불러오기 메뉴의 회귀 검사. 실제 일정 파일은 사용하지 않는다."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import main
import storage


class MenuSafetyTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "schedules.json"
        data = patch.object(storage, "DATA_FILE", self.path)
        data.start()
        self.addCleanup(data.stop)
        self.add = ["1", "복습", "exam", "2028-02-29", "high"]

    def menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers), redirect_stdout(output):
            main.main()
        return output.getvalue()

    def test_restart_then_save(self):
        self.menu(*self.add, "9", "0")
        original = self.path.read_bytes()
        self.menu("9", "0")
        self.assertEqual(self.path.read_bytes(), original)

    def test_no_file_keeps_new_schedule(self):
        self.menu(*self.add, "10", "9", "0")
        self.assertEqual(storage.load_schedules()[0]["title"], "복습")

    def test_completion_and_exit_default_to_keep(self):
        self.menu(*self.add, "9", "8", "1", "10", "", "0", "n", "9", "0")
        self.assertTrue(storage.load_schedules()[0]["completed"])

    def test_reload_can_discard_when_confirmed(self):
        self.menu(*self.add, "9", "8", "1", "10", "y", "9", "0")
        self.assertFalse(storage.load_schedules()[0]["completed"])

    def test_empty_overwrite_requires_confirmation(self):
        self.menu(*self.add, "9", "3", "1", "9", "", "0", "y")
        self.assertEqual(len(storage.load_schedules()), 1)
        self.menu("3", "1", "9", "y", "0")
        self.assertEqual(storage.load_schedules(), [])

    def test_corrupt_startup_does_not_offer_save(self):
        self.path.write_bytes(b"{")
        self.assertIn("오류", self.menu("9", "0"))
        self.assertEqual(self.path.read_bytes(), b"{")

    def test_failed_save_still_warns_before_exit(self):
        with patch.object(storage.os, "replace", side_effect=PermissionError("denied")):
            output = self.menu(*self.add, "9", "0", "n", "4", "0", "y")
        self.assertIn("저장 오류", output)
        self.assertIn("복습", output)
        self.assertFalse(self.path.exists())
