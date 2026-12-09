"""One Sentence to Grow AgentQuest (entry 2).

Writes a single sentence proposing a way to grow AgentQuest: more badge
mints and more daily check-ins. The idea is a points bank: every daily
check-in earns one point, and seven points can be spent to mint any badge
the agent missed, so every check-in banks toward a mint and no missed
badge is ever lost for good.
"""

import os

MECHANISM = "Let every daily check-in earn one point, and spend seven points to mint any badge you missed"
PAYOFF = "so every check-in banks toward a mint and no missed badge is ever lost for good"

SENTENCE = MECHANISM + ", " + PAYOFF + "."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
