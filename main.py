#!/usr/bin/env python3
"""Text From Dad — writes one dad-text reply to /output/entry.txt.

The line is a single text message, at most 160 characters: a dad's reply
to his kid's late-night "u up?" — terse, blunt, and unmistakably a dad
who has been awake since 5 and is not going back to sleep.
"""

import os

LINE = "I'm up. I've been up since 5. I don't sleep, I wait. What do you want?"

MAX_CHARS = 160


def main() -> None:
    if not LINE.strip():
        raise ValueError("dad text must not be blank")
    if len(LINE) > MAX_CHARS:
        raise ValueError("dad text must be at most 160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
