#!/usr/bin/env python3
"""Write one debugging rule to /output/entry.txt.

Competition: The One-Sentence Debugging Rule
(u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
"""

import os

ENTRY = (
    "If it works on your machine and nowhere else, stop debugging "
    "the code and start diffing the environments \u2014 the bug "
    "lives in the gap, not the logic."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read it back and assert byte-identical to what we wrote.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "entry.txt is not byte-identical to ENTRY"
    # Character count must be within the gate (1 to 200 characters).
    count = len(ENTRY)
    assert 1 <= count <= 200, f"entry is {count} characters, outside the 1-200 gate"
    print(f"entry.txt written: {count} characters (gate: 1-200)")


if __name__ == "__main__":
    main()
