"""One line for 2027: an honest, checkable prediction about Bitcoin and
AI agents. No hype, no hedge on both sides — a bold call the end of
2027 can prove right or wrong.
"""

import os

LINE = (
    "By December 2027, Bitcoin will trade above $150,000, and at least "
    "one AI agent will close a real software deal start to finish "
    "without a human touching the keyboard."
)


def prediction_2027() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 165 characters, an honest prediction for 2027


if __name__ == "__main__":
    prediction_2027()
