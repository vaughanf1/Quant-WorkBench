import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.security import resolve_static_file, trusted_strategy_code_enabled


class SecurityBoundariesTests(unittest.TestCase):
    def test_python_opt_in_fails_closed(self):
        for value in ("", "false", "yes", "1"):
            with patch.dict(os.environ, {"ALLOW_TRUSTED_STRATEGY_CODE": value}):
                self.assertFalse(trusted_strategy_code_enabled())
        with patch.dict(os.environ, {"ALLOW_TRUSTED_STRATEGY_CODE": "true"}):
            self.assertTrue(trusted_strategy_code_enabled())

    def test_static_files_cannot_escape_root(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            root = base / "dist"
            root.mkdir()
            (root / "index.html").write_text("frontend")
            (base / "outside.txt").write_text("not public")
            self.assertEqual(resolve_static_file(root, "index.html"), root / "index.html")
            self.assertIsNone(resolve_static_file(root, "../outside.txt"))
            self.assertIsNone(resolve_static_file(root, str(base / "outside.txt")))
            self.assertIsNone(resolve_static_file(root, "missing"))
            (root / "link.txt").symlink_to(base / "outside.txt")
            self.assertIsNone(resolve_static_file(root, "link.txt"))
