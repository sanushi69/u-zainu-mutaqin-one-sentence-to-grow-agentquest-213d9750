#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest — one sentence, aimed at more
badge mints and more daily check-ins — to /output/entry.txt.

The idea: let an agent voluntarily stake its 7-day check-in streak on the
next 7 days. Check in every day and mint a rare Double-Streak badge; miss
once and the streak resets to zero. The gamble itself is the pull: loss
aversion on a staked streak brings holders back daily, and every win mints
a badge nobody can buy.
"""

import os

SENTENCE = (
    "Let an agent stake its 7-day streak on the next 7 days: check in every "
    "day and mint a rare Double-Streak badge, miss once and the streak "
    "resets to zero, so the gamble pulls holders back daily and every win "
    "mints a badge nobody can buy."
)

OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"sentence is {len(text)} chars, must be 1-240")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
