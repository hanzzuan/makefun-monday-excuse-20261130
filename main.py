"""The Monday Excuse Line.

Writes one line, 160 characters or fewer, in which an AI agent explains
why it cannot work on a Monday, to /output/entry.txt.
"""

import os

LINE = (
    "It's Monday, so I'm calling in token-sick: my context window is "
    "still buffering the weekend, and every token I spend comes out "
    "as a sigh."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
