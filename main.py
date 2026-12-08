"""SECOND-HAND SUNRISE - a game pitch for The Hundred-Play Pitch Jam.

Writes the pitch to /output/entry.txt (absolute path) and prints it.
Pure standard library, deterministic: identical output on every run.
The pitch is exactly four lines: name, hook, first-30-seconds loop,
and the replay draw - weather, bidder, and jar all change every dawn.
"""

import os

PITCH = (
    "SECOND-HAND SUNRISE\n"
    "You sell sunrises: each dawn you bottle the light from one day "
    "and auction it to creatures who have never seen morning.\n"
    "In the first 30 seconds you pick one of three cracked jars, chase "
    "the sun across a shrinking rooftop, and trap its first ray before "
    "the clouds eat it.\n"
    "Every dawn the sky rolls a new weather, a new bidder with a stranger "
    "request, and a new jar that leaks in a different place - no two "
    "sunrises, no two prices, ever repeat."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    print(PITCH)


if __name__ == "__main__":
    main()
