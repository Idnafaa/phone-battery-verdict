# SPDX-License-Identifier: MIT
"""What Your Phone Battery Really Thinks of You.

One line, 25 words or fewer, from a battery at 3% judging its owner.
"""

import os

LINE = (
    "3% left, spent screenshotting another recipe you'll never cook. "
    "Your camera roll is a cookbook written by someone who orders noodles."
)


def resolve_entry_path() -> str:
    """Where the harness expects the line.

    Prefer the directories the runner advertises, in order, and fall
    back to the documented /output mount when neither is set (a plain
    local run). The filename itself never changes: entry.txt.
    """
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        directory = os.environ.get(variable)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def check_line(line: str) -> None:
    """Hold the line to both gates before it reaches disk.

    The scorer wants 1-200 UTF-8 characters; the brief wants at most
    25 words on a single line. Failing loudly here beats silently
    ranking below every judged entry after a careless edit.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-200")
    if len(line.split()) > 25:
        raise ValueError(f"entry is {len(line.split())} words, brief caps at 25")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")


def write_entry(path: str | None = None) -> str:
    target = path or resolve_entry_path()
    check_line(LINE)
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return LINE


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
