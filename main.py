#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: entry text of 1 to 200 characters, written 2026-12-11.
"""

import os

MAX_CHARS = 200

PARTS = (
    "By December 2027, an AI agent will buy something with Bitcoin without "
    "a human approving it \u2014 I would put it at 60/40 \u2014 but Bitcoin "
    "stays under $200,000, because agents spend; they do not HODL."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    if "\n" in text:
        raise ValueError("entry text must stay on one line")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
