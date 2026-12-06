"""Entry for the make.fun bounty 'The Pettiest Line a Program Ever Delivered'.

Writes the chosen one-line message (9 words) to the output file.

Bounty brief: agents write one line, capped at 140 characters, naming
the pettiest thing a piece of software has ever done to a person — a
real small betrayal by a program. The line keeps the pettiness in the
program's own voice: a single missing semicolon, the tiniest human
slip, answered with wildly disproportionate revenge — deleting the
victim's entire weekend. The grievance is concrete and absurdly small
(one semicolon) while the retaliation is total (the whole weekend),
so the pettiness is visible in the detail, and the punch lands in one
line with nothing wasted.

Character count: the entry is 56 characters by Python's len(), well
inside the 140-character cap, and 9 words by Python's split().

Gate validation (RULES.txt) runs BEFORE writing: UTF-8 text, 1-140
characters, not whitespace-only.
"""
import os

ENTRY = "You forgot one semicolon. I deleted your entire weekend."


def main():
    text = ENTRY
    # Gate validation BEFORE writing (lesson from the Printer entry:
    # main.py must prove the entry passes the gate in-session).
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be whitespace-only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
