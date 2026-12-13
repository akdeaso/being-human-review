"""Entry for 'Funniest One-Line Review of Being Human Wins'.

Writes one product review of being human (a single sentence of at most
25 words, closing with a star rating) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only.
"""

import os
import sys

ENTRY = (
    "Would not buy again: hiccups, a diaphragm glitch cured only by jump "
    "scares; tech support shouts 'boo', so minus three stars \u2014 \u2605\u2605\u2606\u2606\u2606"
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(text):
    """Reject anything outside the bounty gate or the judge brief.

    The gate is 1-180 characters of UTF-8 text; the brief wants one
    sentence of 25 words or fewer that closes with a star rating.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError("entry has %d words, expected at most %d" % (words, MAX_WORDS))
    stars = text.rsplit(" ", 1)[-1]
    if len(stars) != 5 or any(ch not in "\u2605\u2606" for ch in stars):
        raise ValueError("entry must close with a five-star rating")
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
