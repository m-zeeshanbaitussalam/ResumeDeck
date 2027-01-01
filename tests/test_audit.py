"""Unit tests for ResumeDeck audit helper."""

import tempfile
import unittest
from pathlib import Path

from src.samethread.audit import audit_session_dir


class TestResumeDeckAudit(unittest.TestCase):
    def test_audit_counts_and_sizes(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "a.jsonl").write_text("hello world", encoding="utf-8")
            (Path(tmp) / "b.jsonl").write_text("1234567890", encoding="utf-8")
            rep = audit_session_dir(tmp)
            self.assertTrue(rep["exists"])
            self.assertEqual(rep["file_count"], 2)
            self.assertEqual(rep["total_bytes"], 21)
            self.assertEqual(rep["largest_bytes"], 11)

    def test_missing_dir(self):
        rep = audit_session_dir("x:/__definitely_missing_resumedeck__")
        self.assertFalse(rep["exists"])


if __name__ == "__main__":
    unittest.main()
