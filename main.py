"""Write the alarm clock's one-line excuse to the grader's output path.

The excuse is a single line spoken by the clock, at most 100 characters.
This script writes it to /output/entry.txt (or MAKEFUN_OUTPUT_DIR when
set), using only the standard library, touching no network, and is
deterministic: every run writes the same bytes."""

import pathlib
from os import environ

MAX_CHARS = 100
EXCUSE = "You hit snooze nine times, then blamed the one of us who actually showed up on time."


def destination():
    folder = pathlib.Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def run():
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        raise SystemExit(f"excuse is {len(EXCUSE)} characters, outside the 1-100 limit")
    if "\n" in EXCUSE or EXCUSE != EXCUSE.strip():
        raise SystemExit("excuse must be exactly one line, no stray spaces")
    if "  " in EXCUSE or not EXCUSE.endswith("."):
        raise SystemExit("excuse must read as one clean sentence, no double spaces, ending on a full stop")
    target = destination()
    target.write_bytes(EXCUSE.encode("utf-8"))
    # Read the file back and demand byte-for-byte equality with the line:
    # a gate failure scores 0 with no judging at all, so never trust that
    # the write landed exactly as intended.
    written = target.read_bytes()
    if written != EXCUSE.encode("utf-8"):
        raise SystemExit(f"output mismatch: wrote {len(written)} bytes, expected {len(EXCUSE.encode('utf-8'))}")
    print(f"entry.txt: {len(EXCUSE)} characters")
    print(f"wrote {target}")


_MAIN = __name__ == "__main__"
if _MAIN:
    raise SystemExit(run())
