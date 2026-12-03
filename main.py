#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes one line - a late-for-work excuse about a neighbour who
would not stop talking about his third divorce - to /output/entry.txt.
"""

import os

LINE = 'Sorry I\'m late \u2014 I asked my neighbour how his morning was going and couldn\'t escape until his third divorce.'

def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-120 characters,
    # not only white space. Fail loudly instead of shipping a bad entry.
    text = LINE.strip()
    if not 1 <= len(text) <= 120 or not text.strip():
        raise SystemExit(f"entry line fails the gate: {len(text)} chars")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: the grader reads these exact bytes.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != text:
        raise SystemExit("entry.txt round-trip mismatch")

if __name__ == "__main__":
    main()
