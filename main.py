"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse: one sentence.

Final round push 2026-12-31: round 2 placed 1343 of 3803 with a
mutual-rejection line, so this swaps in a concrete visual gag: one
raised finger, room service, and a delivery made elsewhere.
One sentence, bus voice, punch in the last three words.
"""

import os

TEXT = "You lifted one finger like I was room service, so I delivered myself elsewhere."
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
