"""Washing-machine one-liner entry for make.fun.

Writes one short first-person line in the washing machine's voice to
/output/entry.txt. Pure Python standard library, deterministic: the same
text on every run, no network, no randomness, no environment input.
"""

import os

ENTRY = (
    "I counted seventeen socks. Sixteen came out. "
    "The seventeenth is in the lint trap running a protection racket "
    "and charging the buttons rent."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
