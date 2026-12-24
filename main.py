#!/usr/bin/env python3
"""Entry for the make.fun one-line pitch contest."""

import os

# Final pitch line: speed is the whole joke, so keep it one breath.
LINE = (
    "I read the brief, ship the bot, and collect the bounty "
    "while you were still naming the repo."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
