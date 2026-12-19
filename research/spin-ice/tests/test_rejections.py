"""Negative controls for file corruption, incomplete coverage and wrong labels."""

import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "verification"))
from independent import audit, decode


class CorruptionTests(unittest.TestCase):
    def setUp(self):
        with (HERE / "verification/extensions.csv").open() as f:
            self.header = f.readline()
            self.row = f.readline()
        self.state, self.distance = self.row.strip().split(",")

    def reject(self, rows, pattern):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            path.write_text(self.header + rows)
            with self.assertRaisesRegex(ValueError, pattern), contextlib.redirect_stdout(
                io.StringIO()
            ):
                audit(path)

    def test_missing(self):
        self.reject(self.row, "missing patterns")

    def test_repeated(self):
        self.reject(self.row * 2, "repeated local pattern")

    def test_wrong_distance(self):
        self.reject(f"{self.state},{(int(self.distance)+1)%3}\n", "expected distance")

    def test_malformed(self):
        self.reject(f"{self.state[1:]},0\n", "64 hex digits")

    def test_flipped_bond(self):
        with self.assertRaisesRegex(ValueError, "incorrect charges"):
            decode(f"{int(self.state,16)^1:064x}")


if __name__ == "__main__":
    unittest.main()
