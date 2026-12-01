#!/usr/bin/env python3
"""Ledger input validation tests."""

from __future__ import annotations

import importlib.util
import argparse
import contextlib
import io
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock


SCRIPT = Path(__file__).with_name("karma.py")
SPEC = importlib.util.spec_from_file_location("karma", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
with mock.patch.object(sys, "dont_write_bytecode", True):
    SPEC.loader.exec_module(MODULE)


class LedgerTests(unittest.TestCase):
    def render_review(self, entries):
        output = io.StringIO()
        with mock.patch.object(MODULE, "load", return_value=entries), contextlib.redirect_stdout(output):
            MODULE.review(argparse.Namespace())
        return output.getvalue()

    def test_review_preserves_positive_and_negative_reasons(self):
        entries = [
            {"kind": "positive", "timestamp": "2026-10-04", "reason": "clear proof"},
            {"kind": "negative", "timestamp": "2026-10-04", "reason": "unclear recovery"},
        ]
        before = [item.copy() for item in entries]
        text = self.render_review(entries)
        self.assertIn("K+ 1 | K- 1 (no net score)", text)
        self.assertIn("K+ 2026-10-04 — clear proof", text)
        self.assertIn("K- 2026-10-04 — unclear recovery", text)
        self.assertIn("not Quality ratings or authority", text)
        self.assertEqual(entries, before)

    def test_review_positive_only_does_not_skip_strengths(self):
        text = self.render_review([
            {"kind": "positive", "timestamp": "2026-10-04", "reason": "useful result"}
        ])
        self.assertIn("useful result", text)
        self.assertIn("No K- entries to review.", text)

    def test_review_negative_only_and_empty(self):
        text = self.render_review([
            {"kind": "negative", "timestamp": "2026-10-04", "reason": "waiting"}
        ])
        self.assertIn("No K+ entries to review.", text)
        self.assertIn("waiting", text)
        empty = self.render_review([])
        self.assertIn("K+ 0 | K- 0", empty)
        self.assertIn("No K+ entries", empty)
        self.assertIn("No K- entries", empty)

    def test_review_bounds_each_sign_independently(self):
        entries = [
            {"kind": kind, "timestamp": "2026-10-04", "reason": f"{kind}-{index}"}
            for kind in ("positive", "negative") for index in range(8)
        ]
        text = self.render_review(entries)
        self.assertIn("K+ 8 | K- 8", text)
        for kind in ("positive", "negative"):
            self.assertNotIn(f"{kind}-2", text)
            self.assertIn(f"{kind}-3", text)
            self.assertIn(f"{kind}-7", text)

    def test_valid_entry_loads(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.jsonl"
            path.write_text('{"kind":"positive","timestamp":"2026-09-16","reason":"clear"}\n')
            self.assertEqual(len(MODULE.load(path)), 1)

    def test_non_object_and_missing_fields_fail_with_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.jsonl"
            for data in ('[]\n', '{"kind":"negative"}\n'):
                path.write_text(data)
                with self.assertRaisesRegex(SystemExit, "line 1"):
                    MODULE.load(path)

    def test_control_characters_in_existing_ledger_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.jsonl"
            path.write_text('{"kind":"positive","timestamp":"2026-09-16","reason":"\\u001b[31m"}\n')
            with self.assertRaisesRegex(SystemExit, "unsafe reason"):
                MODULE.load(path)

    def test_add_rejects_corrupt_history_without_appending(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.jsonl"
            original = '{"kind":"negative"}\n'
            path.write_text(original)
            args = argparse.Namespace(kind="positive", reason="clear", evidence=None)
            with mock.patch.object(MODULE, "ledger_path", return_value=path):
                with self.assertRaisesRegex(SystemExit, "line 1"):
                    MODULE.add(args)
            self.assertEqual(path.read_text(), original)

    def test_add_validates_then_appends(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.jsonl"
            args = argparse.Namespace(kind="positive", reason="clear", evidence=None)
            with mock.patch.object(MODULE, "ledger_path", return_value=path):
                MODULE.add(args)
            self.assertEqual(len(MODULE.load(path)), 1)
            self.assertEqual(path.parent.stat().st_mode & 0o777, 0o700)
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)

    def test_add_rejects_control_characters_and_long_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.jsonl"
            with mock.patch.object(MODULE, "ledger_path", return_value=path):
                for reason, evidence in (("line\nforge", None), ("ok", "\x1b[31m"), ("x" * 501, None)):
                    with self.subTest(reason=reason, evidence=evidence):
                        args = argparse.Namespace(kind="positive", reason=reason, evidence=evidence)
                        with self.assertRaisesRegex(SystemExit, "printable characters"):
                            MODULE.add(args)
            self.assertFalse(path.exists())

    def test_add_modes_ignore_umask(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "private" / "ledger.jsonl"
            args = argparse.Namespace(kind="positive", reason="clear", evidence=None)
            original_umask = os.umask(0)
            try:
                with mock.patch.object(MODULE, "ledger_path", return_value=path):
                    MODULE.add(args)
            finally:
                os.umask(original_umask)
            self.assertEqual(path.parent.stat().st_mode & 0o777, 0o700)
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)


if __name__ == "__main__":
    unittest.main()
