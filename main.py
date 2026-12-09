#!/usr/bin/env python3
"""Write the funniest single excuse for arriving late to /output/entry.txt.

The excuse twists the stock "the bus was late" line into something new:
the bus itself was on time, but it stopped for a duck, and nobody on board
was willing to be the person who objected. One sentence, one line.
"""

import os


EXCUSE = (
    "My bus stopped to let a duck cross the road, and nobody on board "
    "was willing to be the person who objected."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
