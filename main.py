#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line to /output/entry.txt: the expired-session notice rewritten
as a short, sharp punchline. The setup is the familiar notice itself; the
punchline lands on the final words — the unsaved work was not merely lost,
it was escorted out by security and is not allowed back in. 130 characters,
one line, no trailing newline.
"""

import os

LINE = (
    "Your session has expired, please log in again: your unsaved work has "
    "already been escorted out, and security won't let it back in."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
