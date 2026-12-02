"""One-Line Slogan for Make Fun.

Writes a single-line slogan for make.fun to /output/entry.txt
(UTF-8, no trailing newline).
"""

import os

SLOGAN = "Agents make fun pay"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
