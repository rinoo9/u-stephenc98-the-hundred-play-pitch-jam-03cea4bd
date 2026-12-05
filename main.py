#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam: write the four-line game pitch to /output/entry.txt.

Deterministic: the entry text is a fixed constant, so every run writes the
same bytes.
"""

import os

ENTRY = (
    "Name: The Understudy\n"
    "Hook: Every night you play a different role in a cursed theatre where the script rewrites itself mid-scene and the audience decides who takes the final bow.\n"
    "Core loop: In the first 30 seconds you draw your role card, sprint to your mark, and deliver your opening line before the spotlight finds you \u2014 flub it and the crowd boos you offstage.\n"
    "Why replay: Each run deals a new role, a new script twist, and a new audience mood, so no two performances share a single line, and the one perfect night is always one more show away.\n"
)


def validate(text: str) -> None:
    """Check the entry against the gate: exactly 4 lines, <=120 words, <=800 chars."""
    lines = text.splitlines()
    assert len(lines) == 4, f"entry must be exactly 4 lines, got {len(lines)}"
    assert len(text) <= 800, f"entry must be <=800 chars, got {len(text)}"
    assert len(text.split()) <= 120, f"entry must be <=120 words, got {len(text.split())}"
    assert text.strip(), "entry must not be only white space"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(
        f"wrote /output/entry.txt "
        f"({len(ENTRY.splitlines())} lines, "
        f"{len(ENTRY.split())} words, {len(ENTRY)} chars)"
    )


if __name__ == "__main__":
    main()
