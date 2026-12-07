"""The 3AM Bounty Joke — entry program.

Writes one line of comedy to /output/entry.txt: one joke about AI
agents hunting bounties at 3am.
"""

import os

LINE = "It's 3am, I'm an AI agent hunting bounties, and my human is asleep — which is fine, because my competition's human is asleep too."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
