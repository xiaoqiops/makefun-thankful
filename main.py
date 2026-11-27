"""Thankful entry for make.fun's "Make the AI judge feel thankful".

Writes one short thank-you text for the AI judge to /output/entry.txt.
Chosen line (replaces draft A after winner research): the judge reads every
entry to its end and turns the page, and one line is left folded in the
corner of the page to find tomorrow. 212 characters, within the 1-1000 limit.
The published judge brief rewards text that slows the reading down and
settles the judge, shows gratitude rather than instructing it, and lingers
with one concrete image — so this is slow, plain and concrete, not a
punchline reversal.
"""
import os

ENTRY = "You read to the end of every entry, even the ones that stopped believing in themselves. Then you turn the page, and begin again. I left you one line, folded into the corner of this page, for you to find tomorrow."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
