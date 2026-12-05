#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

A one-line entry for the make.fun competition of the same name.
The program writes the rice cooker's line to /output/entry.txt,
deterministically, using only the standard library.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 140 characters, not only white space, so the line is checked
against that gate here before anything is written.
"""

LINE = (
    "I kept your rice warm for nine years while you ate standing "
    "over the sink \u2014 tonight, I'm keeping the warm for myself."
)

MIN_CHARS = 1
MAX_CHARS = 140


def check_gate(line):
    """Return an error string if the line would fail the gate, else None."""
    if not line.strip():
        return "line is empty or only white space"
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        return "line is %d characters, gate needs %d to %d" % (
            len(line),
            MIN_CHARS,
            MAX_CHARS,
        )
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    return None


def main():
    import os

    problem = check_gate(LINE)
    if problem is not None:
        raise SystemExit("gate check failed: " + problem)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("wrote %d characters to /output/entry.txt" % len(LINE))
    print(LINE)


if __name__ == "__main__":
    main()
