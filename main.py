"""Letter to Your Future Self: One Crypto Lesson.

Writes the letter to /output/entry.txt (the program/v1 gate path:
UTF-8 text of 1 to 500 characters).

Deterministic: the same bytes on every run. No network, no input
files, no environment secrets, no randomness, no dependencies
beyond the standard library. Exits 0 after writing the entry.
"""

import os

LETTER = """Dear Future Me,

The coins I forgot about for two years did better than every coin I watched. I checked the watched ones forty times a day, sold them scared, bought them back greedy, and paid for it with my sleep.

The forgotten ones just sat there, doing nothing, growing quietly while I wasn't looking.

So remember: buy only what you'd be fine forgetting — then forget it. The market rewards the absent.

— Me"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
