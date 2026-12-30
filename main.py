"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse: one sentence.

Round 1 entry 2026-12-30: the bus was already slowing down, the
passenger looked up from their phone and mouthed "not this one",
and the bus's pride took the wheel. Short, visual, punch at the end,
in the voice of the bus making its excuse.
"""

import os

TEXT = (
    "I was slowing down until you looked up from your phone, met my "
    "headlights, and mouthed 'not this one,' at which point my pride "
    "took the wheel."
)
# gate: one sentence, 1..280 chars, verified locally


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT
    assert TEXT.endswith(".") and TEXT.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
