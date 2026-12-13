#!/usr/bin/env python3
"""One-line Yelp review by a tired wallet rating its owner's spending."""
import os

LINE = "★☆☆☆☆ He bought a $90 gadget at 2 a.m. \"for productivity,\" then paid $14/month to an app he hasn't opened since spring. I am not a wallet, I am a crime scene."


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
