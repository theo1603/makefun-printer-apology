"""The Printer Apology — make.fun bounty entry.

Writes one funny one-line apology from an office printer to /output/entry.txt.
Python standard library only; no network access; fully deterministic.

The line apologises for a jam, names the office's own sins (cheap paper),
and lands the punch at the end: the printer never applied for this job.
"""

import os

ENTRY = (
    "Sorry I jammed on page 47. You feed me paper cheaper than your coffee, "
    "then swear at me like I applied for this job."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
