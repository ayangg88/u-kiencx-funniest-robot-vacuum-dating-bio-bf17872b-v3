#!/usr/bin/env python3
"""Robot vacuum dating bio — make.fun one-liner entry.

Writes a single dating-app bio, supposedly posted by a robot vacuum
cleaner itself, to /output/entry.txt. Deterministic, standard library only.
"""

import os

# The bio: a little machine that does the rounds, collects the crumbs,
# and only asks for two things in return — an emptied bin and a kind word.
ENTRY = "The cat hates me. The dog rides me. I just want someone who empties my bin and tells me I'm a good boy."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
