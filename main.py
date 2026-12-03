#!/usr/bin/env python3
"""Name the Final Boss — writes one original final-boss name.

The name: "The Last Silence".
Three words, seventeen characters. It lands as a final boss because
it is not a monster with a sword, but the quiet that swallows the
world after the last fight — the sound of everything ending.
"""

import os

NAME = "The Last Silence"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
