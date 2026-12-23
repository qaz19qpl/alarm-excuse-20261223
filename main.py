#!/usr/bin/env python3
"""Write one funny line: an alarm clock's excuse for not waking you."""

import os

LINE = (
    "I did ring at 7:00, but you were drooling on your phone with one sock on, "
    "so I hit my own snooze nine times and gave up on today for both of us."
)

assert 1 <= len(LINE) <= 160 and "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
