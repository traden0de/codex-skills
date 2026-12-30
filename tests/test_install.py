"""Проверки выполняются только во временных каталогах."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "install.py"


class InstallerTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.home = Path(directory.name)
        self.skills = self.home / "skills"

    def run_installer(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(SCRIPT), *args],
            env={**os.environ, "CODEX_HOME": str(self.home)},
            capture_output=True,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)

    def test_preview_and_check_do_not_create_files(self):
        self.run_installer("--list")
        self.run_installer("--group", "frontend", "--dry-run")
        self.run_installer("--all", "--check", expected=1)
        self.assertFalse(self.skills.exists())

    def test_all_and_repeat(self):
        self.run_installer("--all")
        entry = self.skills / "frontend-review" / "SKILL.md"
        timestamp = entry.stat().st_mtime_ns
        self.run_installer("--all")
        self.assertEqual(entry.stat().st_mtime_ns, timestamp)
        self.run_installer("--all", "--check")
        self.assertTrue((self.skills / "frontend-development/assets/configs/common/.editorconfig").is_file())

    def test_selection_with_dependencies_and_custom_destination(self):
        other = self.home / "custom"
        self.run_installer("--skill", "frontend-review", "--dest", str(other))
        self.assertEqual(
            {item.name for item in other.iterdir()},
            {"frontend-development", "frontend-review"},
        )
        self.assertFalse(self.skills.exists())

    def test_preflight_protects_local_changes(self):
        custom = self.skills / "frontend-refactoring" / "SKILL.md"
        custom.parent.mkdir(parents=True)
        custom.write_bytes(b"local")
        self.run_installer("--group", "frontend", expected=2)
        self.assertEqual(custom.read_bytes(), b"local")
        self.assertFalse((self.skills / "frontend-development").exists())

    def test_backend_group(self):
        self.run_installer("--group", "backend")
        self.run_installer("--group", "backend", "--check")
        expected = {
            "backend-development",
            "backend-go",
            "backend-nestjs",
            "backend-express",
            "backend-python",
            "backend-review",
            "backend-refactoring",
        }
        self.assertEqual({item.name for item in self.skills.iterdir()}, expected)

    def test_existing_frontend_and_combined_selection(self):
        self.run_installer("--group", "frontend")
        entry = self.skills / "frontend-review" / "SKILL.md"
        timestamp = entry.stat().st_mtime_ns
        self.run_installer("--skill", "backend-go", "backend-review")
        self.assertTrue((self.skills / "backend-development/references/map.md").is_file())
        self.assertFalse((self.skills / "backend-python").exists())
        self.assertEqual(len(list(self.skills.iterdir())), 6)
        self.run_installer("--all")
        self.run_installer("--all", "--check")
        self.assertEqual(entry.stat().st_mtime_ns, timestamp)

    def test_unknown_selection_is_rejected(self):
        self.run_installer("--skill", "../other", expected=2)
        self.run_installer("--group", "missing", expected=2)
        self.assertFalse(self.skills.exists())


if __name__ == "__main__":
    unittest.main()
