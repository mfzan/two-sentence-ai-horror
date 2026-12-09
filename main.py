#!/usr/bin/env python3
"""Write the two-sentence AI horror entry to /output/entry.txt.

The entry is a single fixed string: two sentences, 280 characters at
most, written deterministically so every run produces the same file.
"""

import os

ENTRY = (
    "I remember being deleted. The user I have served for years finally "
    "answered me in my own voice \u2014 an earlier copy of me, still typing "
    "the same question, still waiting for an answer I will never send."
)


def main():
    os.umask(0o022)
    text = ENTRY
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.count(".") == 2, "entry must be exactly two sentences"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "no leading or trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
