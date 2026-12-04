"""A one line plan for turning twenty five dollars into more.

The plan starts with soap, a bucket, and a squeegee.
Flyers carry the offer to shops on nearby streets.
Clean storefront glass is easy for owners to judge.
A fair price per shop keeps the pitch simple.
Eight paying shops reach the stated weekly target.
Refusals do not end the day or waste the supplies.
Car windows in parking lots form the fallback market.
That second offer costs less and takes less time.

This program writes the plan to a single text file.
The output folder wins when the runner provides one.
A local file is used when no output folder exists.
No network call is made at any point during the run.
No input is read from the keyboard or the environment.
The text never changes between runs or machines.
"""

import os


# The plan is stored once, exactly as it should print.
# Prices, the target, and the fallback stay in one line.
PLAN = (
    "Spend $14 on squeegee, bucket and soap plus $11 on flyers; "
    "offer storefront window cleaning at $30 a shop today, target "
    "8 shops for $240 in 7 days; if shops refuse, offer $15 "
    "car-window cleaning in parking lots.\n"
)


def choose_destination():
    """Pick the output path for this run.

    The grading runner mounts an output folder for entries.
    Local runs usually have no such folder at the root.
    Checking first keeps both cases free of surprises.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def write_plan(destination):
    """Write the fixed plan to the chosen destination.

    UTF-8 keeps the bytes stable on every platform.
    The newline setting stops Windows style line endings.
    """
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PLAN)


def main():
    """Run the entry from start to finish."""
    target = choose_destination()
    write_plan(target)


if __name__ == "__main__":
    main()
