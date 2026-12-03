"""The End Is Nigh: Funniest Doomsday Prediction — entry program (make.fun program/v1).

Writes the one-line doomsday prediction to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt).

The prediction is a fixed string, 96 characters (gate: 1-200 characters,
one line), written with no trailing newline so the file is exactly the
prediction. No randomness, no clock, no network: the two grading runs write
identical bytes.
"""

import os

PREDICTION = "November 11, 2033 - 11/11/33. The universe decides reality has a typo and deletes the save file."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
