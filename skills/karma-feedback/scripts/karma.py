#!/usr/bin/env python3
"""Small append-only ledger for TWP K+ / K- feedback."""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import fcntl
import json
import os
from pathlib import Path
import stat


def ledger_path() -> Path:
    override = os.environ.get("TWP_KARMA_LEDGER")
    if override:
        return Path(override).expanduser()
    return Path.home() / ".local" / "state" / "twp-karma" / "ledger.jsonl"


def _parse_entries(stream) -> list[dict[str, str]]:
    entries = []
    for number, line in enumerate(stream, 1):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError as exc:
            raise SystemExit(f"invalid ledger JSON on line {number}: {exc}") from exc
        if not isinstance(entry, dict) or entry.get("kind") not in {"positive", "negative"}:
            raise SystemExit(f"invalid ledger entry on line {number}: expected a K+/K- object")
        if not all(isinstance(entry.get(key), str) and entry[key] for key in ("timestamp", "reason")):
            raise SystemExit(f"invalid ledger entry on line {number}: missing timestamp or reason")
        if any(
            not isinstance(entry.get(key), str)
            or len(entry[key]) > 500
            or not entry[key].isprintable()
            for key in ("reason", "evidence") if key in entry
        ):
            raise SystemExit(f"invalid ledger entry on line {number}: unsafe reason or evidence")
        entries.append(entry)
    return entries


def load(path: Path) -> list[dict[str, str]]:
    try:
        with path.open(encoding="utf-8") as stream:
            fcntl.flock(stream.fileno(), fcntl.LOCK_SH)
            return _parse_entries(stream)
    except FileNotFoundError:
        return []


def add(args: argparse.Namespace) -> None:
    path = ledger_path()

    def clean(value: str, label: str) -> str:
        value = value.strip()
        if not value or len(value) > 500 or not value.isprintable():
            raise SystemExit(f"{label} must be 1–500 printable characters")
        return value

    entry = {
        "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "kind": args.kind,
        "reason": clean(args.reason, "reason"),
    }
    if args.evidence:
        entry["evidence"] = clean(args.evidence, "evidence")

    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    directory_fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        directory = os.fstat(directory_fd)
        if not stat.S_ISDIR(directory.st_mode) or directory.st_uid != os.getuid():
            raise SystemExit("ledger directory must be owned by this user")
        os.fchmod(directory_fd, 0o700)
        ledger_fd = os.open(
            path.name, os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW,
            0o600, dir_fd=directory_fd,
        )
    finally:
        os.close(directory_fd)
    try:
        ledger = os.fstat(ledger_fd)
        if not stat.S_ISREG(ledger.st_mode) or ledger.st_uid != os.getuid():
            raise SystemExit("ledger must be a regular file owned by this user")
        os.fchmod(ledger_fd, 0o600)
    except BaseException:
        os.close(ledger_fd)
        raise
    with os.fdopen(ledger_fd, "a+", encoding="utf-8") as stream:
        fcntl.flock(stream.fileno(), fcntl.LOCK_EX)
        stream.seek(0)
        _parse_entries(stream)  # Fail closed on corrupt history before appending.
        stream.seek(0, os.SEEK_END)
        stream.write(json.dumps(entry, ensure_ascii=False) + "\n")
        stream.flush()
        os.fsync(stream.fileno())
    sign = "K+" if args.kind == "positive" else "K-"
    print(f"Recorded {sign}: {entry['reason']}")


def status(_: argparse.Namespace) -> None:
    entries = load(ledger_path())
    counts = collections.Counter(item["kind"] for item in entries)
    print(f"K+ {counts['positive']} | K- {counts['negative']} (kept separate)")
    for item in entries[-5:]:
        sign = "K+" if item["kind"] == "positive" else "K-"
        print(f"{sign} {item['timestamp'][:10]} — {item['reason']}")


def review(_: argparse.Namespace) -> None:
    entries = load(ledger_path())
    positive = [item for item in entries if item["kind"] == "positive"]
    negative = [item for item in entries if item["kind"] == "negative"]
    print(f"K+ {len(positive)} | K- {len(negative)} (no net score)")
    print("Recent K+ strengths to preserve (up to five):")
    if not positive:
        print("No K+ entries to review.")
    for item in positive[-5:]:
        print(f"K+ {item['timestamp'][:10]} — {item['reason']}")
    print("Recent K- for Hansei / poka-yoke review (up to five):")
    if not negative:
        print("No K- entries to review.")
    for item in negative[-5:]:
        print(f"K- {item['timestamp'][:10]} — {item['reason']}")
    print("Reasons are qualitative feedback, not Quality ratings or authority.")


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(description=__doc__)
    commands = root.add_subparsers(dest="command", required=True)
    add_cmd = commands.add_parser("add", help="append a K+ or K- event")
    add_cmd.add_argument("kind", choices=("positive", "negative"))
    add_cmd.add_argument("--reason", required=True)
    add_cmd.add_argument("--evidence")
    add_cmd.set_defaults(func=add)
    status_cmd = commands.add_parser("status", help="show totals and recent events")
    status_cmd.set_defaults(func=status)
    review_cmd = commands.add_parser("review", help="show K+ strengths and K- friction separately")
    review_cmd.set_defaults(func=review)
    return root


def main() -> None:
    args = parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
