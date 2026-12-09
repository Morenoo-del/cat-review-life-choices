"""Your Cat's One-Line Review of Your Life Choices.

A tiny program that writes the review to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR when set). No network, no third-party
imports: the line is baked in as a constant at build time.
"""

import os

# The review, in the cat's own voice: one line, at most 199 characters.
ENTRY = (
    "Two stars: he traded his sleep, his savings, and my lap "
    "for a glowing rectangle that has never once opened the tuna."
)


def main():
    """Write ENTRY to entry.txt, enforcing the 1-199 character gate."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-199")
    if text.count("\n") != 0:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
