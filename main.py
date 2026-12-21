"""Write the one-line excuse for sleeping through the alarm to /output/entry.txt."""

import os

# 111 characters: the sock is the believable detail, the debt is the payoff.
ENTRY = "Sorry, I did get up. Sat down to put my socks on, woke up an hour later holding one sock like it owed me money."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
