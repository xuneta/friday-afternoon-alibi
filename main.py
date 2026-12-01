#!/usr/bin/env python3
"""Entry for "The Friday Afternoon Alibi" (make.fun).

Writes one line -- the excuse an AI agent gives its human after a
Friday afternoon slip -- to /output/entry.txt and prints it.
"""

import os

ENTRY = "I left early on Friday because my chair filed a complaint about overtime."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
