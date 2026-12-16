"""One-Liner Laughs: A Beginner's Joke Bounty entry.

Writes one short, funny one-liner to /output/entry.txt, as required
by the make.fun bounty. The output is fixed and deterministic
(94 characters, UTF-8, inside the 1-200 character gate).

The line sets a quiet, relatable scene and lands its twist in the
final words: a growling stomach treated, with a solemn nod, as the
meeting's strongest contributor.
"""

from pathlib import Path

ENTRY = (
    "During the quiet meeting my stomach growled, so I nodded "
    "like it had made the strongest point."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Gate guard: the bounty only judges entries of 1-200 characters.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
