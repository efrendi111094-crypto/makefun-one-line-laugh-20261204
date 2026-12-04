"""The One-Line Laugh-Off.

A deterministic, standard-library-only program that writes a single
original one-liner to /output/entry.txt.

The joke is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run. Its twist is an ironic reversal:
the one tool hired to remember everything forgets the one password
that matters, and its owner is locked out of their own life alongside
it -- the punchline lands on "together", which turns a failure into a
shared predicament.
"""

import os

# The one-liner: setup (a password manager, hired to remember),
# reversal (it forgot the master password), punchline (locked out
# together). Invented here; 1-200 characters per the gate.
LINE = (
    "My password manager forgot my master password, so now we're both "
    "locked out of my life together."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = LINE
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert text.strip(), "line must not be only whitespace"
    # One line, one joke: exactly one sentence, so the entry reads in a
    # single breath and lands whole on its own.
    assert text.count(".") == 1, "line must be exactly one sentence"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
