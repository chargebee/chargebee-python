import subprocess
import sys
import unittest
from pathlib import Path


class PackageMetadataTest(unittest.TestCase):
    def test_python_support_classifiers(self):
        classifiers = subprocess.check_output(
            [sys.executable, "setup.py", "--classifiers"],
            cwd=Path(__file__).resolve().parents[1],
            text=True,
            timeout=30,
        ).splitlines()
        self.assertIn("Programming Language :: Python :: 3", classifiers)
        self.assertIn("Programming Language :: Python :: 3 :: Only", classifiers)
        self.assertIn("Programming Language :: Python :: 3.11", classifiers)
