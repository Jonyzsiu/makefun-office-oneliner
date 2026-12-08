"""The Office One-Liner Open: one original joke about office life.

Running this program writes the joke to /output/entry.txt, the file the
make.fun grader reads, and prints it to stdout. The joke is fixed: the
program's job is to deliver it exactly, inside the gate of 1-280
characters of UTF-8 text.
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


def main() -> int:
    joke = JOKE.strip()
    if not joke:
        print("joke must not be blank", file=sys.stderr)
        return 1
    if len(joke) < GATE_MIN or len(joke) > GATE_MAX:
        print(
            f"joke must be {GATE_MIN}-{GATE_MAX} characters, got {len(joke)}",
            file=sys.stderr,
        )
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(joke)
    print(joke)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
