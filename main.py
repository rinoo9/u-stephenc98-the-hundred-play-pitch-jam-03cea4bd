import os


TITLE = "The Final Boss Takes Tuesday Off"

PITCH = (
    "THE FINAL BOSS TAKES TUESDAY OFF\n"
    "\n"
    "Hook: You are the final boss. After 10,000 heroes, you just want one quiet "
    "Tuesday — laundry, soup, a nap. But heroes keep knocking, swords drawn, "
    "monologues ready.\n"
    "\n"
    "Core loop: Each hero arrives with a random weakness and a tragic backstory. "
    "You have no sword, only chores. Deflect the Paladin with a mop, out-debate "
    "the Bard with a tax return, feed the Barbarian soup until he cries. Every "
    "victory buys ten more minutes of peace.\n"
    "\n"
    "Why replay: Heroes are procedurally generated — new classes, weaknesses, "
    "and monologues every run — and your chore loadout reshuffles, so no two "
    "Tuesdays ever end the same way."
)


# One rule on Tuesdays: the boss fights with chores, never with a sword.


def main():
    if not 1 <= len(PITCH) <= 800:
        raise SystemExit(f"pitch must be 1-800 characters, got {len(PITCH)}")
    if not PITCH.strip():
        raise SystemExit("pitch must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH)
    with open(target, "r", encoding="utf-8") as handle:
        if handle.read() != PITCH:
            raise SystemExit("read-back mismatch: entry.txt differs from pitch")
    print(f"wrote {len(PITCH)} characters to {target}")


if __name__ == "__main__":
    main()
