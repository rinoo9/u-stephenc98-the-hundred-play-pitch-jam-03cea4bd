"""Entry for The Hundred-Play Pitch Jam.

Writes the game pitch for RULE ROT to /output/entry.txt.
"""

import os

PITCH = (
    "RULE ROT — a roguelike that deletes one of its own rules every time you die. "
    "Jump dies on run 3. The map dies on run 12. By run 40 you are a nameless dot "
    "in a dark room, and the only rule left is the one you wrote at the start: "
    "never stop moving. Every run lets you invent, trade, or steal a new rule from "
    "the bosses you beat, so no two hundredth runs are ever alike — and the game "
    "only truly ends when you have no rules left to lose."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(PITCH) <= 650, "pitch must be 1-650 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()

# Deterministic: the same pitch is written on every run.
