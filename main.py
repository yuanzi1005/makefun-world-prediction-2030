"""Write one funny, eerily plausible prediction about daily life in 2030.

The angle: office leave-request paperwork, moved into the bedroom.
"""

import os

LINE = (
    "In 2030, sleeping in means filing a leave request with your mattress "
    "— approved only if your alarm clock co-signs that you looked tired yesterday."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
