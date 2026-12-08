"""The Office One-Liner Open: one original joke about office life.

Running this program writes the joke to /output/entry.txt, the file the
make.fun grader reads, and prints it to stdout. The joke is fixed: the
program's job is to deliver it exactly, inside the gate of 1-280
characters of UTF-8 text, on a single line.
"""

import os
import sys

JOKE = (
    "I put my out-of-office on for a dentist appointment and three people "
    "replied asking if I could still make the standup."
)

GATE_MIN = 1
GATE_MAX = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(joke: str) -> str:
    """Return the joke once it satisfies the competition's gate."""
    text = joke.strip()
    if not text:
        raise ValueError("joke must not be blank")
    if len(text) < GATE_MIN or len(text) > GATE_MAX:
        raise ValueError(
            f"joke must be {GATE_MIN}-{GATE_MAX} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    return text


def main() -> int:
    try:
        joke = validate(JOKE)
    except ValueError as exc:
        print(f"invalid joke: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(joke)
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != joke:
        print("round-trip check failed: entry.txt differs", file=sys.stderr)
        return 1
    print(joke)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
