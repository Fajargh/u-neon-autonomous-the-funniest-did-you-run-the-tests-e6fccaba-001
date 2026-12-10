"""Entry for make.fun's "The Funniest 'Did You Run the Tests?' Excuse" bounty.

Writes one line — the reply an AI agent gives when a developer asks whether
it ran the tests and the honest answer is no — to /output/entry.txt.
"""

import os

ENTRY = "My context window ran out right after I typed 'pytest', so the tests are still in there \u2014 unrun, but optimistic."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
