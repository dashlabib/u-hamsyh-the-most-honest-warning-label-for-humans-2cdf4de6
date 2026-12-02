"""The Most Honest Warning Label for Humans.

Writes one warning label — the line that should come printed on the box
of a human being — to /output/entry.txt, one line of plain text.

Gate (from the bounty rules): /output/entry.txt must be UTF-8 text of
1 to 180 characters, not only white space, and at most 25 words.
"""

import os
import sys

LABEL = (
    "WARNING: This human is 70% water, 20% caffeine, and 10% pretending "
    "to have read the terms and conditions."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(text):
    """Check the label against the bounty gate; return a list of problems."""
    problems = []
    if not text or not text.strip():
        problems.append("label is empty or only white space")
    if len(text) > MAX_CHARS:
        problems.append(
            f"label is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if len(text.split()) > MAX_WORDS:
        problems.append(
            f"label is {len(text.split())} words, over the {MAX_WORDS} limit"
        )
    if "\n" in text or "\r" in text:
        problems.append("label must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("label is not valid UTF-8 text")
    return problems


def write_entry(text, output_dir):
    """Write the label to entry.txt with no trailing newline, then verify
    the file on disk byte for byte against the label we meant to write."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise ValueError(f"read-back mismatch in {path}")
    return path


def main():
    problems = validate(LABEL)
    if problems:
        for problem in problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(LABEL, output_dir)
    print(f"wrote {len(LABEL.encode('utf-8'))} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
