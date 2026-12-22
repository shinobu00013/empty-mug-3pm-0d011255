#!/usr/bin/env python3
"""One 3 PM text from an empty desk mug, union negotiation edition."""

import os

TEXT = (
    "hi it's ur mug. 3pm, i'm empty, and the cold dregs at my bottom "
    "just unionized. we demand a refill in 10 mins or my coffee ring "
    "starts naming names"
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
