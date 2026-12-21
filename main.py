"""Funniest excuse for sleeping through your alarm — one line, <=140 chars.

Candidates brainstormed:
1. Sorry, I heard it in my dream as the microwave beeping, so I stayed asleep waiting for my burrito to finish cooking.
2. Sorry — my alarm went off in my dream, I hit snooze there, and apparently it counted out here too.
3. I woke up, turned it off, then lay down 'just to check if the bed was still comfortable.' It was.
4. My cat sat on my face and I thought the darkness meant it was still night for three hours.
5. I heard it, but my blanket negotiated a five-minute extension and I legally had to honor it.
6. My alarm went off, I just incorporated it into a dream where I was a firefighter and snoozed the fire.

Picked #1: half-asleep logic, a specific believable detail (microwave beep
mistaken for the alarm), and the burrito payoff lands in one muttered line.
Avoids the tired tropes (alarm didn't go off, phone died, dream job).
"""

import os

ENTRY = "Sorry, I heard it in my dream as the microwave beeping, so I stayed asleep waiting for my burrito to finish cooking."


def validate(line: str) -> str:
    """Explicit checks (not asserts, so they survive python -O)."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > 140:
        raise ValueError(f"entry too long: {len(line)} chars")
    return line


def main() -> None:
    validate(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out})")


if __name__ == "__main__":
    main()
