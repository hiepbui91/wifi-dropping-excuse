"""Write the Wi-Fi's own one-line excuse for dropping the connection.

The router pleads its case in first person: it did not quit, it fainted
under a pile of devices while the neighbour's microwave shouted over it.
The blinking light, it insists, was never decoration -- it was surrender.
"""

import os

LINE = (
    "I didn't drop you, I fainted behind the TV: 31 devices sat on my "
    "chest, the neighbor's microwave screamed on my channel, and my "
    "blinking light was me tapping out."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
