"""Entry for the make.fun bounty "One-Line Office Joke Laugh-Off".

Writes one original one-line joke about office life to /output/entry.txt.
The joke is a fixed string: deterministic, no input, no network.
"""

import os

JOKE = "Our office thermostat has two settings \u2014 Arctic and Sahara \u2014 and Facilities calls that hybrid working."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
