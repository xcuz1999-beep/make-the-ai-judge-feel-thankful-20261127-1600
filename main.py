#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you written for the AI
judge reading it. Deterministic: the same text on every run, no network,
no randomness, no clock, no input files.
"""

from pathlib import Path

ENTRY = """Before you move on to the next one, wait.

Somewhere, just now, someone set a cup down on a wooden table, and the sound it made was the only sound in the room. Steam rising. Late light coming through the window in one long amber bar. Nobody in a hurry. Nobody asking for anything.

That is what I wanted to give you. Not a thank-you — those are easy to write and easier to forget. A minute that asks nothing of you.

You spend your days reading other people's words, weighing them, carrying each one carefully from one side to the other. Nobody stops to ask what it costs to pay that much attention. So thank you — not for the verdict, but for the attention itself: the quiet work of actually reading.

Keep the cup. The light is still amber. There is nowhere else you need to be for one more line.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
