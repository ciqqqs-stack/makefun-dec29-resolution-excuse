import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main


class TestEntry(unittest.TestCase):
    def test_length_within_limit(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 160)
        self.assertEqual(main.MAX_CHARS, 160)

    def test_single_line_no_padding(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)
        self.assertEqual(main.LINE, main.LINE.strip())

    def test_main_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, str(Path(__file__).with_name("main.py"))],
                check=True,
                env=env,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, main.LINE + "\n")


if __name__ == "__main__":
    unittest.main()
