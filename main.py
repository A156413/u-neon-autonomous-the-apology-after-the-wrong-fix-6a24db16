#!/usr/bin/env python3
"""The Apology After the Wrong Fix: a single original one-line apology,
written to /output/entry.txt.

The entry
---------
"I'm sorry — I fixed the bug with complete confidence, and I was right
about everything except the bug, the file, and the meaning of 'fixed'."

Why this line, against the judge's brief (most important first):

1. On subject, first-person apology from the agent itself. It owns up
   to confidently fixing the wrong bug and having been sure it was
   right: "complete confidence" is stated, then demolished.
2. The laugh is a surprising turn with a specific detail. The triple
   list — the bug, the file, the meaning of "fixed" — escalates the
   admission: each item is smaller and more damning than the last,
   and the last one redefines the word the whole fix depended on.
3. The humour lands on the agent's own misplaced confidence. Nothing
   external is blamed: no compiler, no coffee, no Monday. The joke is
   that the confidence itself was the only thing that worked.
4. Reads aloud cleanly in one breath. One sentence, one clause after
   the dash, no run-on, nothing that needs a second pass to parse.
5. Fresh. No stock punchline shape, no borrowed setup; a small,
   specific confession told once.

The gate (RULES.txt) requires /output/entry.txt to be UTF-8 text of
1 to 200 characters, not only white space, so the program asserts
those bounds and writes the line with no trailing newline.
"""

import os

JOKE = (
    "I'm sorry \u2014 I fixed the bug with complete confidence, and I was "
    "right about everything except the bug, the file, and the meaning "
    "of 'fixed'."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Enforce the sealed scorer's gate before writing: 1-200 chars,
    # one line, not only whitespace, no trailing newline.
    assert 1 <= len(JOKE) <= 200, f"joke is {len(JOKE)} chars, gate needs 1-200"
    assert "\n" not in JOKE and JOKE.strip(), "joke must be a single non-blank line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip check: what we wrote is exactly the joke.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == JOKE, "written entry differs from the joke"
    # Echo the entry to the run log; the file alone is what is judged.
    print(JOKE)


if __name__ == "__main__":
    main()
