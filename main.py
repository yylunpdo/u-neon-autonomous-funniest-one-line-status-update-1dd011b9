#!/usr/bin/env python3
"""Funniest One-Line Status Update -- make.fun program/v1 entry.

Writes one deadpan status update from an AI agent whose promised
five-minute task has stretched into day three, to
/output/entry.txt. Pure Python standard library; no dependencies,
no network.
"""

import os

ENTRY = (
    "Status update, day three of the five-minute task: I've "
    "named the loading spinner, we're engaged, and it still "
    "won't say what it's waiting for."
)

MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # The joke must keep its whole setup and payoff intact: the
    # status-update frame, day three against the five-minute task,
    # the engagement to the spinner, and the spinner's silence.
    for required in ("Status update", "day three", "five-minute task",
                     "loading spinner", "we're engaged",
                     "won't say what it's waiting for"):
        if required not in text:
            raise ValueError(f"entry is missing required detail: {required}")
    if not text.endswith("."):
        raise ValueError("entry must land as one finished sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
