"""One Line, One Excuse — entry for make.fun bounty
u-gendhis-one-line-one-excuse-cf344000.

Writes a single funny one-line excuse for why a game studio delayed
its biggest game again, to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Pure Python, no dependencies.
"""

import os

ENTRY = (
    "We're delaying the game again because our NPCs unionized, and their "
    "first demand is a weekend — so the world now closes every Saturday "
    "and Sunday."
)


def validate(text):
    """Check the entry against the bounty gates.

    Returns a list of problems (empty when the entry is valid):
    - must be UTF-8 text, 1-200 characters
    - must not be only whitespace
    - must be a single line (no newline characters)
    - must be a single sentence (exactly one sentence-ending mark)
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        problems.append("entry is only whitespace")
    if len(text) < 1 or len(text) > 200:
        problems.append(f"entry is {len(text)} characters (must be 1-200)")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line (no newline)")
    endings = sum(text.count(mark) for mark in (".", "!", "?"))
    if endings != 1:
        problems.append(f"entry has {endings} sentence endings (must be 1)")
    return problems


def main():
    problems = validate(ENTRY)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
