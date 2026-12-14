#!/usr/bin/env python3
"""Write the funniest one-line late excuse to entry.txt.

Draft notes (how this line was chosen):
- The judge brief ranks freshness first after basic validity, so I
  ruled out traffic, alarms, trains, and the dog eating anything.
- I wanted a small everyday kindness that escalates: holding a door
  is something everyone has done and nobody plans time for.
- The twist is a promotion nobody asked for: one polite gesture
  turns the speaker into the building's unofficial greeter.
- "Accidentally became" does the comic work, because it frames a
  social trap as a job change that happened without consent.
- I kept "Sorry I'm late" up front so it reads instantly as an
  excuse said out loud to a boss, a friend, or a date.
- An earlier draft ended at "a receiving line", which was neat but
  abstract; "greeter for the whole building" gives a clearer picture.
- I avoided a second clause explaining the delay, because the brief
  rewards one tight beat and punishes rambling.
- The humour pokes at politeness itself, not at any group, which
  keeps it good-natured.
- Length check: the line sits well under the 160-character gate, so
  no word is padding and the punch lands before it can sag.
- The em dash gives the spoken pause before the confession, the way
  a person would actually deliver it while slightly out of breath.
"""

import os
import sys

# The excuse itself: one sentence, one beat, no cliches.
ENTRY = (
    "Sorry I'm late — I held the door for one person and "
    "accidentally became the greeter for the whole building."
)

# Gate from RULES.txt: UTF-8 text of 1 to 160 characters,
# not only white space. Refuse to write anything outside it.
MIN_CHARS = 1
MAX_CHARS = 160


def check_gate(text):
    """Return a list of gate problems; empty means the text passes."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only white space")
    if len(text) < MIN_CHARS:
        problems.append(f"entry is {len(text)} chars, below {MIN_CHARS}")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, above {MAX_CHARS}")
    # Single sentence: exactly one sentence-ending mark, at the end.
    if text.count(".") + text.count("!") + text.count("?") != 1:
        problems.append("entry must be a single sentence")
    if not text.endswith("."):
        problems.append("entry must end with a full stop")
    return problems


def main():
    problems = check_gate(ENTRY)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    # Re-read what landed on disk and gate-check that exact text, so a
    # truncated or mangled write can never slip through as valid.
    with open(out_path, encoding="utf-8") as handle:
        written = handle.read().strip()
    problems = check_gate(written)
    if problems or written != ENTRY:
        for problem in problems:
            print(f"gate check failed after write: {problem}",
                  file=sys.stderr)
        if written != ENTRY:
            print("written text differs from the intended entry",
                  file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
