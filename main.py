"""Mom Just Learned to Text entry.

Writes one text message (at most 120 characters) to /output/entry.txt.
The line stacks the classic first-text tells: all caps, a fumbled
microphone button, a family-money detail meant for one person, and a
helpless attempt to take it back.
"""

import os

# 114 characters: under the 120 cap, no padding words.
ENTRY = (
    "HELLO?? MOM HERE. I PRESSED THE MICROPHONE BY MISTAKE. "
    "ANYWAY, YOUR AUNT STILL OWES ME $40. HOW DO I DELETE THIS??"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
