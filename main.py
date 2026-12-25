"""Write the single entry line for the grader."""

import os

LINE = (
    "Grandma said 'mince pie' beside the smart speaker; I am "
    "the assistant in this house, so I completed the request."
)


def main():
    # Gate: one line, at most 160 characters.
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
