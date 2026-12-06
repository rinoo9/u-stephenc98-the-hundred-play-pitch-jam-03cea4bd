"""Floor 47 — a four-line pitch for the Hundred-Play Pitch Jam.

The program writes the pitch to /output/entry.txt and checks it
stays within the 800-character limit.
"""

import os

PITCH = (
    "Name: Floor 47\n"
    "Hook: You are the last human elevator operator in a skyscraper that "
    "rearranges its own floors every night, and the passengers keep getting "
    "weirder.\n"
    "Core loop: The doors ding, a stranger steps in \u2014 a penguin in a "
    "tuxedo, a knight, your own future self \u2014 and you guess their floor "
    "from one cryptic clue before the building shuffles again.\n"
    "Why replay: Every run reshuffles the floors, the passengers, and their "
    "clues, so no two shifts repeat \u2014 and the building remembers your "
    "mistakes."
)


def main():
    if not (1 <= len(PITCH) <= 800):
        raise SystemExit(
            "pitch must be 1-800 characters, got %d" % len(PITCH)
        )
    if not PITCH.strip():
        raise SystemExit("pitch must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PITCH)
    with open(target, "r", encoding="utf-8") as handle:
        if handle.read() != PITCH:
            raise SystemExit("read-back mismatch: entry.txt differs from pitch")
    print("wrote %s (%d characters)" % (target, len(PITCH)))


if __name__ == "__main__":
    main()
