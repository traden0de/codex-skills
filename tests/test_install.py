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
        self.assertFalse((self.home / "AGENTS.md").exists())
        self.assertTrue((self.skills / "frontend-development/assets/configs/common/.editorconfig").is_file())

    def test_global_agents_preview_install_and_repeat(self):
        target = self.home / "AGENTS.md"
        self.run_installer("--global-agents", "--dry-run")
        self.run_installer("--global-agents", "--check", expected=1)
        self.assertFalse(target.exists())

        self.run_installer("--global-agents")
        self.assertEqual(target.read_bytes(), (ROOT / "global/AGENTS.md").read_bytes())
        timestamp = target.stat().st_mtime_ns
        self.run_installer("--global-agents")
        self.run_installer("--global-agents", "--check")
        self.assertEqual(target.stat().st_mtime_ns, timestamp)
        self.assertFalse(self.skills.exists())

    def test_global_agents_custom_home(self):
        other = self.home / "other"
        selection = ("--global-agents", "--dest", str(other))
        self.run_installer(*selection, "--dry-run")
        self.assertFalse(other.exists())
        self.run_installer(*selection)
        self.run_installer(*selection, "--check")
        self.assertTrue((other / "AGENTS.md").is_file())
        self.assertFalse((self.home / "AGENTS.md").exists())

    def test_global_agents_are_a_separate_selection(self):
        self.run_installer("--all", "--global-agents", expected=2)
        self.assertFalse((self.home / "AGENTS.md").exists())
        self.assertFalse(self.skills.exists())

    def test_global_agents_keep_local_instructions(self):
        target = self.home / "AGENTS.md"
        target.write_bytes(b"personal rules")
        for mode in [("--dry-run",), (), ("--check",)]:
            self.run_installer("--global-agents", *mode, expected=2)
            self.assertEqual(target.read_bytes(), b"personal rules")

    def test_global_agents_detect_active_override(self):
        override = self.home / "AGENTS.override.md"
        override.write_bytes(b"my override")
        self.run_installer("--global-agents", expected=2)
        self.assertFalse((self.home / "AGENTS.md").exists())
        self.assertEqual(override.read_bytes(), b"my override")

        override.write_bytes(b"")
        self.run_installer("--global-agents")
        override.write_bytes(b"new override")
        self.run_installer("--global-agents", "--check", expected=2)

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
