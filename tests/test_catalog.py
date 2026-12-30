"""Проверки связности каталога без установки внешних зависимостей."""

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
CATALOG = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))


class CatalogTests(unittest.TestCase):
    def test_registered_skills(self):
        names = {path.name for path in SKILLS.iterdir() if path.is_dir()}
        self.assertEqual(names, set(CATALOG))

        for name, metadata in CATALOG.items():
            with self.subTest(skill=name):
                self.assertTrue((SKILLS / name / "SKILL.md").is_file())
                self.assertTrue((SKILLS / name / "agents/openai.yaml").is_file())
                self.assertTrue(set(metadata["requires"]) <= names)

    def test_global_profiles_match_catalog(self):
        rules = (ROOT / "global/AGENTS.md").read_text(encoding="utf-8")
        profiles = set(re.findall(r"`((?:frontend|backend)-[a-z0-9-]+)`", rules))
        expected = {
            name for name, metadata in CATALOG.items()
            if metadata["group"] in {"frontend", "backend"}
        }
        self.assertEqual(profiles, expected)

    def test_references_and_dependencies(self):
        files = [
            ROOT / "README.md",
            ROOT / "AGENTS.md",
            ROOT / "global/AGENTS.md",
            *(ROOT / "docs").rglob("*.md"),
            *SKILLS.rglob("*.md"),
        ]

        for file in files:
            relative = file.relative_to(ROOT)

            text = file.read_text(encoding="utf-8")

            for url in re.findall(r"\]\(([^)]+)\)", text):
                if url.startswith(("https://", "http://", "#", "mailto:")):
                    continue

                target = (file.parent / url.split("#")[0]).resolve()
                self.assertTrue(target.is_relative_to(ROOT), f"{file} → {url}")
                self.assertTrue(target.exists(), f"{file} → {url}")

                if relative.parts[0] == "skills":
                    name = relative.parts[1]
                    permitted = {name, *CATALOG[name]["requires"]}
                    self.assertTrue(
                        any(target.is_relative_to(SKILLS / dep) for dep in permitted),
                        f"Недоступная ссылка при выборочной установке {name} → {url}",
                    )


if __name__ == "__main__":
    unittest.main()
