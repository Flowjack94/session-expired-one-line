#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line to /output/entry.txt: the expired-session notice rewritten
as a short, sharp punchline. The setup is the familiar notice itself; the
punchline lands on the final words — the unsaved work was not merely lost,
it was escorted out by security and is not allowed back in. 130 characters,
one line, no trailing newline.

Before writing, main() runs a runtime self-check on the line itself: it must
be 1-199 characters and exactly one line (no newline characters), so a bad
edit fails loudly instead of shipping a malformed entry.
"""

import os

LINE = (
    "Your session has expired, please log in again: your unsaved work has "
    "already been escorted out, and security won't let it back in."
)


def main():
    # Runtime self-check: the entry must be exactly one line, 1-199 chars.
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"entry must be 1-199 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be exactly one line (no newline)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
