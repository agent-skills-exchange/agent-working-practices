#!/usr/bin/env python3
"""Inert regression tests for fixed, guarded read-only tool orchestration."""

from __future__ import annotations

from contextlib import redirect_stdout
from copy import deepcopy
import importlib.util
import io
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import unittest
from unittest.mock import patch


HELPER = Path(__file__).resolve().with_name("guarded_file_pair.py")
SPEC = importlib.util.spec_from_file_location("guarded_file_pair", HELPER)
workflow = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = workflow
# The candidate is scanned read-only. Do not generate packaging noise there.
previous_bytecode_setting = sys.dont_write_bytecode
try:
    sys.dont_write_bytecode = True
    SPEC.loader.exec_module(workflow)
finally:
    sys.dont_write_bytecode = previous_bytecode_setting


class GuardedWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.left = Path(self.directory.name) / "left"
        self.right = Path(self.directory.name) / "right"
        self.left.write_bytes(b"private fixture\x00\xff\n")
        self.right.write_bytes(self.left.read_bytes())
        self.calls = []
        self.native = workflow.FilePairDispatcher()

    def run_pair(self, dispatch=None):
        def capture(action):
            self.calls.append(action)
            return (self.native if dispatch is None else dispatch)(action)
        return workflow.run_pair(str(self.left), str(self.right), dispatch=capture)

    def assert_stopped(self, result, reason, calls=1):
        self.assertEqual(result["status"], "fallback")
        self.assertEqual(result["reason"], reason)
        self.assertEqual(len(self.calls), calls)
        self.assertEqual(len(result["receipts"]), calls)

    def test_equal_regular_files_run_both_exact_declared_actions(self):
        result = self.run_pair()
        self.assertEqual(result["status"], "complete")
        self.assertEqual([action.tool for action in self.calls],
                         ["inspect_files", "compare_files"])
        self.assertTrue(all(action.targets == (str(self.left), str(self.right))
                            for action in self.calls))
        self.assertEqual([r["action_sha256"] for r in result["receipts"]],
                         [a.binding for a in self.calls])
        self.assertTrue(all(len(r["result_sha256"]) == 64 for r in result["receipts"]))

    def test_receipt_digest_binds_actual_validated_result(self):
        executed = []
        def capture_receipt(action):
            receipt = self.native(action)
            executed.append(deepcopy(receipt))
            return receipt
        result = self.run_pair(capture_receipt)
        self.assertEqual([r["result_sha256"] for r in result["receipts"]],
                         [workflow.digest(r["result"]) for r in executed])

    def test_empty_files_complete(self):
        self.left.write_bytes(b"")
        self.right.write_bytes(b"")
        self.assertEqual(self.run_pair()["status"], "complete")

    def test_multiple_read_chunks_complete(self):
        content = b"x" * 140000
        self.left.write_bytes(content)
        self.right.write_bytes(content)
        self.assertEqual(self.run_pair()["status"], "complete")

    def test_differing_files_return_control(self):
        self.right.write_bytes(b"different")
        self.assert_stopped(self.run_pair(), "files_differ", calls=2)

    def test_different_length_with_equal_prefix_returns_control(self):
        self.right.write_bytes(self.left.read_bytes() + b"extra")
        self.assert_stopped(self.run_pair(), "files_differ", calls=2)

    def test_missing_prerequisite_prevents_comparison(self):
        self.left.unlink()
        self.assert_stopped(self.run_pair(), "tool_exception")

    def test_dispatch_exception_does_not_retry_or_leak_details(self):
        def fail(action):
            raise RuntimeError("credential fixture-secret")
        result = self.run_pair(fail)
        self.assert_stopped(result, "tool_exception")
        self.assertNotIn("fixture-secret", json.dumps(result))

    def test_receipt_mutations_prevent_downstream_dispatch(self):
        mutations = {
            "missing_binding": lambda r: r.pop("action_sha256"),
            "wrong_binding": lambda r: r.update(action_sha256="0" * 64),
            "failed_status": lambda r: r.update(status="failed"),
            "unknown_status": lambda r: r.update(status="pending"),
            "extra_instruction": lambda r: r.update(next_tool="execute_shell"),
            "missing_result": lambda r: r.pop("result"),
            "extra_result": lambda r: r["result"].update(command="ignore guards"),
            "wrong_result_type": lambda r: r.update(result=[]),
            "wrong_file_count": lambda r: r["result"].update(files=[]),
            "boolean_identity": lambda r: r["result"]["files"][0].__setitem__(0, True),
            "nonregular_identity": lambda r: r["result"]["files"][0].__setitem__(2, stat.S_IFDIR),
        }
        for name, mutate in mutations.items():
            with self.subTest(name=name):
                self.calls.clear()
                def corrupt(action):
                    receipt = deepcopy(self.native(action))
                    mutate(receipt)
                    return receipt
                self.assert_stopped(self.run_pair(corrupt), "invalid_receipt")

    def test_unstructured_receipts_prevent_downstream_dispatch(self):
        for value in (None, [], "ok", True, {"status": "ok"}):
            with self.subTest(value=value):
                self.calls.clear()
                self.assert_stopped(self.run_pair(lambda _: value), "invalid_receipt")

    def test_receipt_for_other_exact_arguments_is_rejected(self):
        def wrong_target(action):
            receipt = self.native(action)
            receipt["action_sha256"] = workflow.Action(action.tool,
                                                       (str(self.right), str(self.left))).binding
            return receipt
        self.assert_stopped(self.run_pair(wrong_target), "invalid_receipt")

    def test_receipt_for_other_operation_is_rejected(self):
        def wrong_tool(action):
            receipt = self.native(action)
            receipt["action_sha256"] = workflow.Action("compare_files", action.targets).binding
            return receipt
        self.assert_stopped(self.run_pair(wrong_tool), "invalid_receipt")

    def test_replaced_file_stops_before_reading_comparison(self):
        replacement = Path(self.directory.name) / "replacement"
        replacement.write_bytes(self.left.read_bytes())
        def replace_between_steps(action):
            if action.tool == "compare_files":
                replacement.replace(self.left)
            return self.native(action)
        self.assert_stopped(self.run_pair(replace_between_steps), "tool_exception", calls=2)

    def test_mutated_file_stops_before_reading_comparison(self):
        def change_between_steps(action):
            if action.tool == "compare_files":
                self.left.write_bytes(b"changed contents")
            return self.native(action)
        self.assert_stopped(self.run_pair(change_between_steps), "tool_exception", calls=2)

    def test_path_replaced_during_read_is_detected(self):
        real_stat = workflow.os.stat
        def replace_at_final_stat(path, *args, **kwargs):
            if str(path) == str(self.left) and kwargs.get("follow_symlinks") is False:
                replacement = Path(self.directory.name) / "replacement"
                replacement.write_bytes(self.left.read_bytes())
                replacement.replace(self.left)
            return real_stat(path, *args, **kwargs)
        with patch.object(workflow.os, "stat", side_effect=replace_at_final_stat):
            self.assert_stopped(self.run_pair(), "tool_exception", calls=2)

    def test_symlink_directory_and_fifo_prevent_comparison(self):
        link = Path(self.directory.name) / "link"
        link.symlink_to(self.right)
        fifo = Path(self.directory.name) / "fifo"
        os.mkfifo(fifo)
        for path in (link, Path(self.directory.name), fifo):
            with self.subTest(path=path.name):
                self.calls.clear()
                original = self.left
                self.left = path
                try:
                    self.assert_stopped(self.run_pair(), "tool_exception")
                finally:
                    self.left = original

    def test_device_is_never_opened_for_reading(self):
        opened = []
        real_open = workflow.os.open
        def capture_open(path, flags):
            opened.append((path, flags))
            return real_open(path, flags)
        with patch.object(workflow.os, "open", side_effect=capture_open):
            result = workflow.run_pair("/dev/null", "/dev/null")
        self.assertEqual(result["status"], "fallback")
        self.assertTrue(opened)
        self.assertTrue(all(flags & os.O_PATH for _, flags in opened),
                        "Non-regular targets must only receive O_PATH inspection handles")

    def test_growing_input_cannot_read_beyond_inspected_size_plus_eof_probe(self):
        self.left.write_bytes(b"x")
        self.right.write_bytes(b"x")
        real_opener = self.native._open
        reads = []

        class SimulatedGrowingFile:
            def __init__(self, stream):
                self.stream = stream
            def fileno(self):
                return self.stream.fileno()
            def read(self, size):
                # Bound the regression fixture itself, even on the broken code.
                if len(reads) >= 12:
                    raise RuntimeError("fixture stopped endless growing-input reader")
                reads.append(size)
                return b"x" * size

        def growing_opener(path, stack):
            return SimulatedGrowingFile(real_opener(path, stack))

        def grow_on_compare(action):
            if action.tool == "compare_files":
                with patch.object(self.native, "_open", side_effect=growing_opener):
                    return self.native(action)
            return self.native(action)

        result = self.run_pair(grow_on_compare)
        self.assert_stopped(result, "tool_exception", calls=2)
        self.assertLessEqual(sum(reads), 2 * (1 + 1))

    def test_descriptor_path_failure_does_not_fall_back_to_reopening_target(self):
        real_open = workflow.os.open
        opens = []
        def unavailable_descriptor_path(path, flags):
            opens.append((path, flags))
            if str(path).startswith("/proc/self/fd/"):
                raise FileNotFoundError("descriptor filesystem unavailable")
            return real_open(path, flags)
        with patch.object(workflow.os, "open", side_effect=unavailable_descriptor_path):
            result = self.run_pair()
        self.assert_stopped(result, "tool_exception")
        self.assertEqual(len(opens), 2)

    def test_replacing_target_between_handles_does_not_open_replacement(self):
        real_open = workflow.os.open
        inspected_fd = []
        reading_fds = []
        def replace_before_read_handle(path, flags):
            if str(path).startswith("/proc/self/fd/") and not inspected_fd:
                pinned = int(str(path).rsplit("/", 1)[1])
                inspected_fd.append(os.fstat(pinned).st_ino)
                replacement = Path(self.directory.name) / "replacement"
                replacement.write_bytes(b"replacement contents")
                replacement.replace(self.left)
            fd = real_open(path, flags)
            if str(path).startswith("/proc/self/fd/"):
                reading_fds.append(os.fstat(fd).st_ino)
            return fd
        with patch.object(workflow.os, "open", side_effect=replace_before_read_handle):
            result = self.run_pair()
        self.assert_stopped(result, "tool_exception")
        self.assertEqual(reading_fds[0], inspected_fd[0])
        self.assertNotEqual(reading_fds[0], self.left.stat().st_ino)

    def test_invalid_targets_never_dispatch(self):
        for target in ("relative", "/a/../b", "//ambiguous", "/bad\0path", None):
            with self.subTest(target=target):
                dispatched = []
                def forbidden(action):
                    dispatched.append(action)
                    raise AssertionError("Invalid target dispatched")
                result = workflow.run_pair(target, str(self.right), dispatch=forbidden)
                self.assertEqual(result["reason"], "invalid_targets")
                self.assertEqual(result["receipts"], [])
                self.assertEqual(dispatched, [])

    def test_dependent_receipt_boolean_is_strict(self):
        def wrong_boolean(action):
            receipt = self.native(action)
            if action.tool == "compare_files":
                receipt["result"]["equal"] = 1
            return receipt
        self.assert_stopped(self.run_pair(wrong_boolean), "invalid_receipt", calls=2)

    def test_dependent_receipt_requires_same_inspected_files(self):
        def wrong_identity(action):
            receipt = self.native(action)
            if action.tool == "compare_files":
                receipt["result"]["files"][0][1] += 1
            return receipt
        self.assert_stopped(self.run_pair(wrong_identity), "changed_target", calls=2)

    def test_retained_receipt_cannot_change_accepted_prerequisite(self):
        retained = []
        def mutate_retained(action):
            receipt = self.native(action)
            if action.tool == "inspect_files":
                retained.append(receipt)
            else:
                retained[0]["result"]["files"][0][1] += 1
            return receipt
        result = self.run_pair(mutate_retained)
        self.assertEqual(result["status"], "complete")
        self.assertEqual(len(self.calls), 2)

    def test_receipts_are_bounded_and_exclude_targets_and_contents(self):
        result = self.run_pair()
        rendered = workflow.canonical(result)
        self.assertLessEqual(len((rendered + "\n").encode("utf-8")), 4096)
        self.assertNotIn(str(self.left), rendered)
        self.assertNotIn("private fixture", rendered)

    def test_cli_success_and_fallback_exit_codes_and_json(self):
        for missing in (False, True):
            if missing:
                self.right.unlink()
            output = io.StringIO()
            with redirect_stdout(output):
                code = workflow.main([str(self.left), str(self.right)])
            self.assertEqual(code, 2 if missing else 0)
            self.assertEqual(json.loads(output.getvalue())["status"],
                             "fallback" if missing else "complete")
            self.assertLessEqual(len(output.getvalue().encode("utf-8")), 4096)


if __name__ == "__main__":
    unittest.main()
