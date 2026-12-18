#!/usr/bin/env python3
# Midnight, a humming fridge, and one hopeful bowl of rice.
import os
import pathlib

MESSAGE = "At midnight the fridge light is the only spotlight where leftover rice gets to audition as a main character."
CAP = 280


def sanity(text):
    # Four quick checks before anything touches disk.
    problems = []
    if not text:
        problems.append("empty")
    if len(text) > CAP:
        problems.append("over cap")
    if "\n" in text:
        problems.append("not single-line")
    if not text.endswith("."):
        problems.append("missing period")
    if problems:
        raise SystemExit("invalid line: " + ", ".join(problems))


def pick_dir():
    # Environment decides the stage; /output is the last resort.
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return pathlib.Path(value)
    return pathlib.Path("/output")


def main():
    sanity(MESSAGE)
    stage = pick_dir()
    stage.mkdir(parents=True, exist_ok=True)
    with open(stage / "entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")
    print(MESSAGE)


if __name__ == "__main__":
    main()
