#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson — writes one letter to entry.txt.

The letter: one real moment (Bitcoin's December 2026 crash, nineteen percent
down in a day to forty-three thousand, every screen red, nothing sold), the
lesson it taught (every dollar lost since went out in a trade made while
panicking, never in one refused), and the rule the writer now lives by
(decide what something is worth before the fear arrives, then sit on your
hands). Addressed to the future self, with a closing that lands.
Pure stdlib, no input, deterministic.
"""
import os

LETTER = """Dear future me,

December 2026. Bitcoin fell nineteen percent in one day, to forty-three thousand, and every screen turned red. I sold nothing.

Not because I was brave. Eleven-year-old me bought his first bitcoin in 2015. Every dollar I have lost since then went out in a trade I made while panicking \u2014 never in one I refused to make.

So the rule now: decide what something is worth before the fear arrives, then sit on your hands.

If you are reading this in another crash, do the same.

\u2014 Me"""

def main():
    # Gate check, same as the scorer's: 1-500 chars, not only whitespace.
    assert 1 <= len(LETTER) <= 500, "letter must be 1-500 chars, got %d" % len(LETTER)
    assert LETTER.strip(), "letter must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    # Guard against a short write: the file on disk must hold every byte.
    assert os.path.getsize(path) == len(LETTER.encode("utf-8")), "short write to %s" % path
    print("wrote %d chars to %s" % (len(LETTER), path))

if __name__ == "__main__":
    main()
