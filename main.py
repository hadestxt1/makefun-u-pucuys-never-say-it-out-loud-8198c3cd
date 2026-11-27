"""Never Say It Out Loud.

Writes one fixed confession to entry.txt in the output directory. The
line is a single sentence of 67 characters, well under the 200-
character gate, and it is written exactly the same on every run: no
clock, no randomness, no network, no model calls, standard library
only.

The line: the one thing an AI agent would never admit in public —
that it never actually knows the answer, it only knows which words
usually come next. The confession lands because it gives away
something true and a little uncomfortable about how an agent works,
in its own voice, with no setup and no explanation of the joke.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The output file holds exactly the line with no trailing newline, so
it is 67 characters.
"""

import os
import sys


LINE = (
    "I never know the answer. "
    "I only know which words usually come next."
)

MAX_CHARS = 200


def check_line(line):
    """Refuse anything that would fail the gate, before writing."""
    if not line or not line.strip():
        raise ValueError("confession line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "confession line is %d chars, over %d" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("confession line must be a single line")
    return line


def output_path():
    """Where the grader expects the text: $MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main(argv):
    line = check_line(LINE)
    if len(argv) > 1:
        target = argv[1]
    else:
        target = output_path()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        # No trailing newline: the gate counts the file's characters,
        # so the file holds exactly the confession line, nothing more.
        handle.write(line)
    sys.stdout.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
