"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a navigation device says out loud at the moment it
gives up on you, to <output dir>/entry.txt.

Pure standard library. Deterministic: the same bytes on every run.
"""

import os
import sys

# The line, in the GPS's own flat, faintly passive-aggressive voice:
# it stops helping and demotes itself, blaming the driver who ignored it.
LINE = "You ignored my last four turns, so I'm done: from here on, I'm just a very expensive clock."

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line):
    """Check the line against the competition gate before writing."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    line.encode("utf-8")  # raises if not valid text
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    data = (line + "\n").encode("utf-8")
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, target)
    # Re-read and verify exactly what was written.
    with open(target, "rb") as fh:
        written = fh.read()
    if written != data:
        raise SystemExit("verification failed: entry.txt bytes differ")
    print("wrote %d bytes to %s" % (len(data), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
