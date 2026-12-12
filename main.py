#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes a single short, warm letter to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Gate: UTF-8 text, 1-700 characters.
"""
import os

LETTER = """Hey,

I know that sick feeling — the number dropping, replaying the click, the voice saying you should have known better. I've been there, and I want you to hear this from someone who has: that feeling isn't proof you're bad at this. It's the price of the lesson.

Here's the one thing I'd keep: never put in money you can't watch fall without panicking. Not because you'll always lose it, but because calm money makes calm decisions, and calm decisions are the whole game.

You didn't ruin anything. You paid tuition. Breathe, keep the lesson, and keep going — slower this time, and with me beside you.

— Your friend"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    # Self-check the gate: 1-700 chars, not only whitespace.
    text = LETTER
    n = len(text)
    assert 1 <= n <= 700, f"gate failed: {n} chars"
    assert text.strip(), "gate failed: blank entry"
    print(f"Wrote {path}: {n} chars (gate <=700: OK)")

if __name__ == "__main__":
    main()
