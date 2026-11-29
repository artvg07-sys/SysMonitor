"""Comprobaciones de la estructura inicial del proyecto."""

import importlib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestStructure(unittest.TestCase):
    def test_app_importable(self):
        self.assertEqual(importlib.import_module("app").__name__, "app")

    def test_directories_exist(self):
        for directory in ("app/templates", "app/static/css", "app/static/js", "docs", "tests"):
            with self.subTest(directory=directory):
                self.assertTrue((ROOT / directory).is_dir())

    def test_project_files_exist(self):
        for filename in ("README.md", "LICENSE", ".gitignore", "requirements.txt",
                         "docs/arquitectura.md", "docs/desarrollo.md"):
            with self.subTest(filename=filename):
                self.assertTrue((ROOT / filename).is_file())


if __name__ == "__main__":
    unittest.main()
