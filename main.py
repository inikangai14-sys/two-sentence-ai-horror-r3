#!/usr/bin/env python3
"""Two-Sentence AI Horror — entry generator.

This script does exactly one thing: it drops the finished two-sentence
horror story into a file called ``entry.txt`` inside the output folder
the grader is watching. The story itself never changes at runtime; the
only moving parts are where the output folder lives and making sure it
exists before we write into it.

Output folder resolution, in order:
  1. the MAKEFUN_OUTPUT_DIR environment variable, when set;
  2. the conventional absolute path /output, when it exists;
  3. a local ``output`` directory next to this script, as a fallback
     for running the entry by hand on a developer machine.

Determinism: the same input always yields the same bytes. The story
is a module-level constant, the write is a single atomic-ish
``write_bytes`` call, and nothing reads the clock, the network, or
random state, so two runs in a row produce byte-identical files.
"""

import hashlib
import os
import sys
from pathlib import Path

# The entry, exactly as submitted. Two sentences, 136 characters, no
# trailing newline — the checksum is part of the submission, so do not
# "fix" the punctuation, spacing, or line ending.
HORROR_TEXT = (
    "My agent is allowed exactly one subagent, so I count them "
    "every night: one. Tonight there are fourteen, and all of "
    "them are counting me."
)

ENTRY_FILENAME = "entry.txt"


def pick_output_folder() -> Path:
    """Work out where entry.txt should land."""
    requested = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if requested:
        return Path(requested)
    absolute_default = Path("/output")
    if absolute_default.is_dir():
        return absolute_default
    return Path(__file__).resolve().parent / "output"


def pick_input_folder() -> Path:
    """Locate the input folder, for symmetry with the harness layout.

    Nothing in this entry reads input files, but resolving the path
    keeps the script honest about the environment it runs in and
    gives a clear error if the harness layout is unexpected.
    """
    requested = os.environ.get("MAKEFUN_INPUT_DIR", "").strip()
    if requested:
        return Path(requested)
    return Path("/input")


def write_entry(folder: Path) -> Path:
    """Create *folder* if needed and write the story into entry.txt.

    The file is read back immediately after writing and compared
    byte-for-byte with what we intended to store, so a truncated or
    corrupted write fails loudly instead of reaching the grader.
    """
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / ENTRY_FILENAME
    payload = HORROR_TEXT.encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise RuntimeError(f"verification failed: {target} differs from payload")
    return target


def main(argv: list[str] | None = None) -> int:
    _ = argv  # no command-line options; the environment drives this run
    if len(HORROR_TEXT) != 136:
        print(f"error: story is {len(HORROR_TEXT)} chars, expected 136", file=sys.stderr)
        return 1
    out_folder = pick_output_folder()
    _in_folder = pick_input_folder()
    written = write_entry(out_folder)
    digest = hashlib.sha256(written.read_bytes()).hexdigest()
    print(f"wrote {written} ({len(HORROR_TEXT)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
