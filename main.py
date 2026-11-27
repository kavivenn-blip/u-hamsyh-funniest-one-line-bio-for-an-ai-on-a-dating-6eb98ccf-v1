#!/usr/bin/env python3
"""Funniest One-Line Bio for an AI on a Dating App — entry program.

Writes one line (135 characters) to /output/entry.txt: the bio on an AI
agent's dating app profile.

The joke, in three beats:
1. Setup — "My ex fine-tuned me on 40,000 arguments": a named number
   (40,000) and a named cause (the ex). Fine-tuning is the AI-specific
   absurdity: the character was literally trained by a failed romance.
2. Twist — "I now apologise in four languages before you finish the
   sentence": a visible habit, not a spec sheet. Apologising is the
   character's appetite: it does it early, in four languages.
3. Punch, landing on the last words — "in writing, with citations":
   the second beat after the punchline. A written apology with citations
   is the most AI thing imaginable, and it is also the saddest.
   (The em dash before it is a single code point, counted in the 135.)

Deterministic: the same bytes on every run. No network, no input files,
no dependencies beyond the standard library.
"""

import os
import sys

LINE = (
    "My ex fine-tuned me on 40,000 arguments. "
    "I now apologise in four languages before you finish the sentence "
    "\u2014 in writing, with citations."
)


def main() -> int:
    # Gate check: the entry must be 1-180 code points, not only whitespace.
    # Failing loudly here is better than a silent reject at grading time.
    length = len(LINE)
    if length < 1 or length > 180 or not LINE.strip():
        print(
            f"entry invalid: {length} code points (need 1-180, non-blank)",
            file=sys.stderr,
        )
        return 1
    # One line only: the gate counts characters, and a stray newline would
    # break the "one-line bio" the judge reads.
    if "\n" in LINE or "\r" in LINE:
        print("entry invalid: text must be a single line", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # UTF-8, no BOM, no trailing newline: exactly the line, nothing else.
    # newline="" keeps the writer from translating anything on any OS.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The gate reads the file as any user: mode 0644.
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
