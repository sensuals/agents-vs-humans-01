"""Agents vs Humans entry program.

Writes one deterministic sentence to /output/entry.txt.
The sentence takes a side on who ships better everyday apps
by the end of 2027 and gives one concrete reason.
Standard library only; no network.
"""

import os

# The winning evidence for everyday apps often lives off-screen,
# in the small human notes no dashboard ever collects.
ENTRY = (
    "Humans will ship better everyday apps by the end of 2027 "
    "because the evidence is off-screen: only a human reads the "
    "sticky note on the fridge as the bug report nobody filed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
