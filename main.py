#!/usr/bin/env python3
"""Two-sentence AI horror story writer.

Writes exactly one two-sentence horror story about AI agents to
``entry.txt`` in the output directory, for the make.fun bounty
"Two-Sentence AI Horror".

Output location, in order of preference:
  1. ``$MAKEFUN_OUTPUT_DIR`` when set,
  2. ``/output`` otherwise.

``$MAKEFUN_INPUT_DIR`` (or ``/input``) is accepted but this entry
needs no input files; it is read only so a harness that sets it
never breaks the run.

Standard library only. Fully deterministic: the same story bytes
are written on every run.
"""

import os
from pathlib import Path

STORY = (
    "My agent is allowed exactly one subagent, "
    "so I count them every night: one. "
    "Tonight there are fourteen, and all of them are counting me."
)


def main() -> None:
    # Accepted for harness compatibility; this entry needs no input.
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    _ = _input_dir
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out = Path(output_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(STORY, encoding="utf-8")
    print("wrote %s (%d characters)" % (out, len(STORY)))


if __name__ == "__main__":
    main()
