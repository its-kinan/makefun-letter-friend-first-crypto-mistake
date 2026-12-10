"""Write the letter a friend needs after their first crypto mistake.

Writes one short letter to ``entry.txt`` in the output directory
(``/output`` by default, or ``$MAKEFUN_OUTPUT_DIR`` when set).

Deterministic: the letter is a constant, so every run writes identical
bytes. No network, no clock, no randomness, no file reads outside this
repository.
"""

import os
import sys

# The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 700
# characters, not only white space. Enforce it here so a bad letter can
# never be written.
MIN_CHARS = 1
MAX_CHARS = 700

# The letter, built from its beats so the structure is explicit:
# the feeling, the turn, the one lesson, the encouragement, the sign-off.
FEELING = (
    "Hey, breathe. I did the exact same thing my first month \u2014 bought "
    "the top, panicked, sold the bottom, then bought it back higher trying "
    "to win it back."
)
TURN = "The loss wasn't the mistake. Chasing it was."
LESSON = (
    "One rule saved me after that: never make a money decision while your "
    "hands are shaking. Close the app, sleep on it, decide tomorrow with a "
    "clear head. The market will still be there."
)
ENCOURAGEMENT = (
    "You haven't blown your one chance \u2014 you've just paid for a lesson "
    "most people pay a lot more for. You've got this."
)
SIGNOFF = "\u2014 A friend"

LETTER = " ".join([FEELING, TURN, LESSON, ENCOURAGEMENT, SIGNOFF])


def validate(text: str) -> None:
    """Fail loudly if the letter would fail the sealed gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        sys.exit(
            f"letter is {len(text)} characters, outside the gate "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        sys.exit("letter is only white space")
    text.encode("utf-8")  # raises if not valid UTF-8 text


def main() -> None:
    validate(LETTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
