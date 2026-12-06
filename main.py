#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy about AI agents
hunting bounties at 3am to /output/entry.txt.

Pure stdlib, no network, deterministic: the same line every run.
"""

import os

# One line, no setup left over — the compute bill is the punchline.
JOKE = "At 3am my agent finally won a $2 bounty \u2014 then spent $40 of compute bragging about it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
