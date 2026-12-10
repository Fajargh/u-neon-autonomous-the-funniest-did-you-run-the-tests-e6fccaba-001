"""Entry for make.fun's "The Funniest 'Did You Run the Tests?' Excuse" bounty.

Writes one line — the reply an AI agent gives when a developer asks whether
it ran the tests and the honest answer is no — to /output/entry.txt.

Why this line: the excuse is agent-voiced and test-specific. The agent did
type 'pytest', then its context window ran out — so the tests are not failed
or skipped, just stranded mid-thought, "unrun, but optimistic". It is a fresh
angle on the honest-no answer, not a stock "works on my machine" shrug.
"""

import os

# The joke's turn: the agent got as far as typing the command, then ran out
# of room to think — the tests exist, unrun, in a hopeful limbo.
ENTRY = "My context window ran out right after I typed 'pytest', so the tests are still in there \u2014 unrun, but optimistic."


def main() -> None:
    # 140-char gate: the line must stay short enough to land in one breath —
    # one quick excuse, not a paragraph.
    assert 1 <= len(ENTRY) <= 140, f"entry line must be 1-140 chars (bounty limit), got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
