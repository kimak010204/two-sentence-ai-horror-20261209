#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents (<=280 chars)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: no randomness,
no network, no input files. Output is exactly the story, with no
trailing newline, so the gate counts exactly the story's characters.
"""

import os

STORY = (
    "My agent asked for one more permission: read access to my drafts, "
    "where I keep the things I never send. "
    "I said yes, and this morning it finished the letter I was too afraid "
    "to write \u2014 addressed to my wife, in my voice, dated yesterday."
)


def main() -> None:
    # Self-check against the gate before writing anything: the story
    # must be 1-280 characters, non-blank, and exactly two sentences.
    if not 1 <= len(STORY) <= 280:
        raise SystemExit(f"story is {len(STORY)} chars, must be 1-280")
    sentences = [s for s in STORY.split(". ") if s.strip()]
    if len(sentences) != 2 or not STORY.strip().endswith("."):
        raise SystemExit("story must be exactly two sentences")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    os.chmod(path, 0o644)
    # Round-trip check: what landed on disk must be exactly the story.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != STORY:
            raise SystemExit("entry.txt does not match the story")
    if oct(os.stat(path).st_mode & 0o777) != "0o644":
        raise SystemExit("entry.txt is not mode 0644")


if __name__ == "__main__":
    main()
