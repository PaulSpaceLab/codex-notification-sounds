import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import install


@unittest.skipIf(sys.version_info < (3, 11), "setup requires tomllib")
class SetupTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "config.toml"
        self.cmd = ["C:\\Python 3\\python.exe", "D:\\提示音\\notify.py"]

    def test_new_and_repeat(self):
        import tomllib
        install.install(self.path, self.cmd)
        before = self.path.read_bytes()
        self.assertEqual(tomllib.loads(before.decode()), {"notify": self.cmd})
        self.assertEqual(install.install(self.path, self.cmd), "Already configured.")
        self.assertEqual(self.path.read_bytes(), before)

    def test_keep_comments_tables_and_line_endings(self):
        original = b"# notify example\r\n[tools]\r\nother=true\r\n"
        self.path.write_bytes(original)
        install.install(self.path, self.cmd)
        self.assertEqual(self.path.read_bytes().split(b"\r\n", 1)[1], original)

    def test_decline_other_hooks_and_invalid_toml(self):
        for raw in (b'notify = [\n"other"\n]', b'"notify"=[]', b'[broken', b'\xff'):
            self.path.write_bytes(raw)
            with self.assertRaises(ValueError):
                install.install(self.path, self.cmd)
            self.assertEqual(self.path.read_bytes(), raw)

    def test_hardlink(self):
        self.path.write_bytes(b"# keep")
        os.link(self.path, self.path.with_suffix(".link"))
        with self.assertRaises(ValueError):
            install.install(self.path, self.cmd)

    def test_replace_failure(self):
        self.path.write_bytes(b"# keep")
        with patch("install.os.replace", side_effect=OSError), self.assertRaises(OSError):
            install.install(self.path, self.cmd)
        self.assertEqual(self.path.read_bytes(), b"# keep")
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])
