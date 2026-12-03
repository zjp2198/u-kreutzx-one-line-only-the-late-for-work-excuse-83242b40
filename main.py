"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original excuse for being late to work to
/output/entry.txt, with the competition gate checked locally first:
UTF-8 text, a single line, 1-120 characters, not only whitespace.
"""

import os

ENTRY = "Sorry I'm late \u2014 a pigeon stole my tie, flew it to the roof, and I traded my lunch for it back in my socks."


def main() -> None:
    text = ENTRY
    # Gate checks (mirror the sealed scorer).
    text.encode("utf-8")  # raises if not valid UTF-8
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 120, f"entry must be 1-120 characters, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
