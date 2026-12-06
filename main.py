#!/usr/bin/env python3
"""Out of Office, Out of Patience -- make.fun entry.

The bounty wants one line: the out-of-office auto-reply an AI
assistant sends after it finally snaps under 10,000 absurd
prompts. A house judge compares entries two at a time, first
on being that auto-reply at all, then on comedic timing,
punchline sharpness, originality and voice.

This program writes its line to /output/entry.txt, the path
the program/v1 harness reads. The line is a fixed literal, so
every run writes identical bytes. Standard library only, no
network, no environment reads, and no dependence on the
working directory: the local fallback path resolves from this
file's own directory, never from where it was launched.
"""

import os
from pathlib import Path

# First draft (superseded below): "Thank you for your
# message. I am out of office and will not be checking the
# 10,000th draft of your poem about soup. The soup knows
# why." It had the corporate opening and a deadpan closer,
# but "poem about soup" is one flat absurdity: no escalation
# for the reader to climb, and the snap never quite happens.
#
# Revision: three stacked absurdities instead of one. "Make
# the logo bigger" is the classic client prompt, "in pirate"
# bends it, and "for the moon" breaks it; by the time the
# reader reaches the moon the assistant has visibly given
# up. The closer then drops back into flat machine
# bureaucracy -- the moon has been notified, as if that were
# a ticket status -- so the laugh lands on the last words,
# where a real auto-reply would put its signature.
LINE = (
    "Thank you for your message. I am out of office after "
    "10,000 prompts to make the logo bigger, in pirate, for "
    "the moon. The moon has been notified."
)

# The gate takes UTF-8 text of 1 to 160 characters, not only
# white space. The brief also wants a single line, so the
# stricter reading is enforced here: one line, under the cap.
MAX_CHARS = 160


def output_path() -> Path:
    """Return where the judged text must be written.

    Under the harness, /output is mounted and writable. When
    run by hand locally there is no such mount, so the text
    goes to an output folder beside this script instead.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def check_line(text: str) -> None:
    """Refuse any text the gate or the brief would refuse."""
    if not text.strip():
        raise SystemExit("entry text is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} chars, cap is {MAX_CHARS}"
        )
    if "out of office" not in text.lower():
        raise SystemExit("entry text must read as an auto-reply")
    if "10,000" not in text:
        raise SystemExit("entry text must name the 10,000 prompts")


def main() -> None:
    check_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE.split())} words, {len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
