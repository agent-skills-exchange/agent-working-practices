#!/usr/bin/env python3
"""Fixed read-only sequence: inspect a file pair, then guarded byte comparison.

No framework installation, arbitrary tool dispatch, or internal callback hook.
The caller supplies scoped targets; a dispatcher must be trusted host code.
"""

from __future__ import annotations

import argparse
from contextlib import ExitStack
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import stat
from typing import Callable


def canonical(value: object) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(value: object) -> str:
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Action:
    tool: str
    targets: tuple[str, str]

    @property
    def binding(self) -> str:
        return digest({"tool": self.tool, "arguments": {"targets": self.targets}})


def identity(info: os.stat_result) -> list[int]:
    return [info.st_dev, info.st_ino, info.st_mode, info.st_size,
            info.st_mtime_ns, info.st_ctime_ns]


def valid_files(value: object) -> bool:
    return (type(value) is list and len(value) == 2
            and all(type(item) is list and len(item) == 6
                    and all(type(part) is int for part in item)
                    and item[0] >= 0 and item[1] >= 0
                    and stat.S_ISREG(item[2]) and item[3] >= 0
                    for item in value))


def valid_receipt(receipt: object, action: Action) -> bool:
    if type(receipt) is not dict or set(receipt) != {"action_sha256", "status", "result"}:
        return False
    if receipt["action_sha256"] != action.binding or receipt["status"] != "ok":
        return False
    result = receipt["result"]
    expected = {"files"} if action.tool == "inspect_files" else {"files", "equal"}
    return (type(result) is dict and set(result) == expected
            and valid_files(result["files"])
            and (action.tool == "inspect_files" or type(result["equal"]) is bool))


class FilePairDispatcher:
    """Only the two fixed regular-file operations; never eval or subprocess."""

    def __init__(self) -> None:
        self._inspected: tuple[tuple[str, str], list[list[int]]] | None = None

    @staticmethod
    def _open(path: str, stack: ExitStack):
        # O_PATH inspects without invoking a device's data-open operation.
        # Reopen only the pinned, verified regular inode, not the mutable path.
        # Requires Linux procfs; unavailable primitives fail closed. These checks
        # are not a hostile-kernel/same-user isolation boundary.
        if str(Path(path).resolve(strict=True)) != path:
            raise ValueError("noncanonical_target")
        pinned = os.open(path, os.O_PATH | os.O_NOFOLLOW | os.O_CLOEXEC)
        stack.callback(os.close, pinned)
        inspected = os.fstat(pinned)
        if not stat.S_ISREG(inspected.st_mode):
            raise ValueError("nonregular_target")
        fd = os.open(f"/proc/self/fd/{pinned}", os.O_RDONLY | os.O_NONBLOCK | os.O_CLOEXEC)
        try:
            stream = os.fdopen(fd, "rb", buffering=0)
        except Exception:
            os.close(fd)
            raise
        stack.enter_context(stream)
        if identity(os.fstat(stream.fileno())) != identity(inspected):
            raise ValueError("changed_target")
        return stream

    def __call__(self, action: Action) -> dict:
        if action.tool not in {"inspect_files", "compare_files"}:
            raise ValueError("unknown_operation")
        with ExitStack() as stack:
            streams = [self._open(path, stack) for path in action.targets]
            before = [identity(os.fstat(stream.fileno())) for stream in streams]
            if action.tool == "inspect_files":
                self._inspected = (action.targets, before)
                result = {"files": before}
            else:
                if self._inspected != (action.targets, before):
                    raise ValueError("changed_target")
                equal = before[0][3] == before[1][3]
                remaining = before[0][3] if equal else 0
                # The declared input sizes, not an arbitrary quota, bound work.
                # A writer cannot extend the loop indefinitely by moving EOF.
                while equal and remaining:
                    count = min(65536, remaining)
                    left, right = (stream.read(count) for stream in streams)
                    if len(left) != count or len(right) != count:
                        raise ValueError("changed_target")
                    if [identity(os.fstat(stream.fileno())) for stream in streams] != before:
                        raise ValueError("changed_target")
                    equal = left == right
                    remaining -= count
                if equal and any(stream.read(1) for stream in streams):
                    raise ValueError("changed_target")
                after = [identity(os.fstat(stream.fileno())) for stream in streams]
                # Check that each path still names its opened file as well.
                named = [identity(os.stat(path, follow_symlinks=False))
                         for path in action.targets]
                if before != after or before != named:
                    raise ValueError("changed_target")
                result = {"files": after, "equal": equal}
        return {"action_sha256": action.binding, "status": "ok", "result": result}


def run_pair(left: str, right: str, *,
             dispatch: Callable[[Action], object] | None = None) -> dict:
    """Return bounded, sanitised receipts; fallback never dispatches a next step."""
    targets = (left, right)
    plan = tuple(Action(tool, targets) for tool in ("inspect_files", "compare_files"))
    outcome = {"status": "fallback", "reason": "invalid_targets",
               "plan_sha256": None, "receipts": []}
    if not all(type(path) is str and Path(path).is_absolute()
               and str(Path(path)) == path and ".." not in Path(path).parts
               and not path.startswith("//") and "\0" not in path for path in targets):
        return outcome
    outcome["plan_sha256"] = digest([action.binding for action in plan])
    execute = FilePairDispatcher() if dispatch is None else dispatch
    inspected = None
    for action in plan:
        receipt_summary = {"action_sha256": action.binding, "status": "attempted"}
        outcome["receipts"].append(receipt_summary)
        try:
            receipt = execute(action)
        except Exception:
            # Raw exceptions can contain private paths, contents or credentials.
            receipt_summary["status"] = "exception"
            outcome["reason"] = "tool_exception"
            return outcome
        try:
            accepted = valid_receipt(receipt, action)
            result_hash = digest(receipt["result"]) if accepted else None
        except Exception:
            accepted = False
        if not accepted:
            receipt_summary["status"] = "rejected"
            outcome["reason"] = "invalid_receipt"
            return outcome
        receipt_summary["status"] = "accepted"
        receipt_summary["result_sha256"] = result_hash
        if action.tool == "inspect_files":
            # Copy immutable evidence; a dispatcher must not mutate prerequisites
            # through a retained reference on the dependent invocation.
            inspected = tuple(tuple(parts) for parts in receipt["result"]["files"])
        elif tuple(tuple(parts) for parts in receipt["result"]["files"]) != inspected:
            receipt_summary["status"] = "rejected"
            outcome["reason"] = "changed_target"
            return outcome
        elif not receipt["result"]["equal"]:
            outcome["reason"] = "files_differ"
            return outcome
    outcome.update(status="complete", reason="unchanged_files_equal")
    return outcome


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", help="Exact absolute canonical regular-file path")
    parser.add_argument("right", help="Exact absolute canonical regular-file path")
    arguments = parser.parse_args(argv)
    outcome = run_pair(arguments.left, arguments.right)
    rendered = canonical(outcome)
    # This is the host's ordinary evidence-return limit, not a spending quota.
    if len((rendered + "\n").encode("utf-8")) > 4096:
        rendered = canonical({"status": "fallback", "reason": "receipt_overflow"})
        outcome = {"status": "fallback"}
    print(rendered)
    return 0 if outcome["status"] == "complete" else 2


if __name__ == "__main__":
    raise SystemExit(main())
