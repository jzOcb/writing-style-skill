import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class StoragePathTests(unittest.TestCase):
    def test_skill_paths_use_detected_claude_memory_root(self):
        with tempfile.TemporaryDirectory() as temporary_home:
            home = Path(temporary_home)
            (home / ".claude").mkdir()
            environment = {**os.environ, "HOME": temporary_home}

            subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts" / "observe.py"),
                    "record-original",
                    "--text",
                    "draft",
                    "--skill",
                    "sample-style",
                ],
                check=True,
                capture_output=True,
                env=environment,
                text=True,
            )
            subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts" / "improve.py"),
                    "show",
                    "--skill",
                    "sample-style",
                ],
                check=True,
                capture_output=True,
                env=environment,
                text=True,
            )

            memory = home / ".claude" / "memory"
            logs = memory / "skill-runs" / "sample-style"
            self.assertEqual(len(list(logs.glob("*.jsonl"))), 1)
            self.assertTrue(
                (memory / "skill-proposals" / "sample-style").is_dir()
            )
            self.assertTrue(
                (memory / "skill-backups" / "sample-style").is_dir()
            )
            self.assertFalse((home / "clawd").exists())


if __name__ == "__main__":
    unittest.main()
