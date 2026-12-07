#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes one single-sentence roast of overhyped AI agents to /output/entry.txt.
Stdlib only. See STRATEGY.md for why this line was chosen.
"""

import os

ENTRY = "The agent's boldest act of autonomy was cc'ing itself on an email asking you for permission."


def main() -> None:
    text = ENTRY.strip()
    # Gate self-check: UTF-8, 1-160 characters, one sentence.
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.count(".") == 1 and text.endswith("."), "entry must be a single sentence"
    assert text == text.encode("utf-8").decode("utf-8"), "entry must be valid UTF-8"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
