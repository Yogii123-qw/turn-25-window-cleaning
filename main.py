"""Entry for Turn $25 Into More in 7 Days: One Line.

Writes one fixed plan to /output/entry.txt when that
directory exists, and to entry.txt in the current directory otherwise.
"""

import os

# The entry text: 212 characters with the final newline, inside the
# 1 to 240 gate. Split, price, target, and fallback in one line.
TEXT = (
    "Spend $14 on squeegee, bucket and soap plus $11 on flyers; "
    "offer storefront window cleaning at $30 a shop today, target "
    "8 shops for $240 in 7 days; if shops refuse, offer $15 "
    "car-window cleaning in parking lots.\n"
)


def main() -> None:
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
