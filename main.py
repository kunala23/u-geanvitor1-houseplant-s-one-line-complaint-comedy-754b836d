"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Writes one short text-message line to /output/entry.txt, falling back
to ./output/entry.txt when /output is not writable (local testing).
"""

import os

# Final line, tightened after the first gate check: "Day 7" makes the
# week concrete, the fake plant's impossible offer is the surprise,
# and the closing jab turns it into quiet guilt aimed at the owner.
# Contractions and short beats keep it sounding like a real text.
LINE = (
    "Day 7 without water: the fake plant just offered me a drink. "
    "It doesn't have one, but at least it tried."
)


def output_path():
    """Return the grader path when possible, else a local fallback."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(path)
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
