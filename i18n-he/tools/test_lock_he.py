"""Regression tests: python3 -m unittest discover -s i18n-he/tools -p 'test_*.py'."""
import tempfile
import unittest
from pathlib import Path

import lock_he


class WorkspaceVersionTests(unittest.TestCase):
    def test_existing_fork_package_follows_workspace_bump(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "Cargo.toml").write_text('[workspace.package]\nversion = "0.21.0"\n')
            manifest = root / lock_he.MANIFEST
            manifest.parent.mkdir(parents=True)
            manifest.write_text('[package]\nname = "wordcraft-proof-he"\nversion.workspace = true\n[dependencies]\n')
            lock = ('version = 4\n\n[[package]]\nname = "unrelated"\nversion = "0.18.1"\n\n'
                    '[[package]]\nname = "wordcraft-proof-he"\nversion = "0.18.1"\ndependencies = [\n]\n')
            self.assertTrue(lock_he.problems(lock, root))
            fixed, notes = lock_he.fix(lock, root)
            self.assertEqual(lock_he.problems(fixed, root), [])
            self.assertIn('name = "unrelated"\nversion = "0.18.1"', fixed)
            self.assertIn('name = "wordcraft-proof-he"\nversion = "0.21.0"', fixed)
            self.assertTrue(notes)
            self.assertEqual(lock_he.fix(fixed, root), (fixed, []))


if __name__ == "__main__":
    unittest.main()
