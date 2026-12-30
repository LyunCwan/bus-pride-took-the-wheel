"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse: one sentence.

Round 2 push 2026-12-31: round 1 placed 1396 of 2990 with a longer
pride joke, so this cuts to the shortest mutual rejection: the
passenger saw the bus, would not stand for it, and the bus agreed.
One sentence, bus voice, punch in the last three words.
"""

import os

TEXT = "I saw you see me, decide I was not worth standing for, and I agreed."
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
