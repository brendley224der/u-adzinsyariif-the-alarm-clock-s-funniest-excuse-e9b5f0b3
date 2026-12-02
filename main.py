"""The Alarm Clock's Funniest Excuse entry.

Writes one line — the excuse an alarm clock gives for failing to wake
its owner — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when
set, for local testing). Deterministic: the same bytes on every run —
no randomness, no network, no clock, standard library only.

The line is judged pairwise by an AI judge on: how hard the joke lands,
how much it sounds like a clock with a personality of its own, and
whether the punch survives being so short. So the clock doesn't just
apologise — it quits mid-shift and climbs into bed with its owner: the
excuse is the clock doing exactly what the owner did.
"""
import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINE = "I rang nine times. On the tenth, I gave up and joined you."


def validate(text: str) -> str:
    """Return the entry line, enforcing the gate the scorer applies.

    The gate counts the entry text itself: one line, 1-100 characters,
    not only whitespace. Count the line without its trailing newline,
    and reject any embedded newline so the file can never hold two lines.
    """
    line = text.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 100:
        raise ValueError(f"line must be 1-100 chars, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return line


def main() -> None:
    text = validate(LINE)
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
    Path(OUTPUT_DIR, "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
