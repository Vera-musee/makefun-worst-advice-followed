#!/usr/bin/env python3
"""Bad advice, faithfully followed, itemised losses."""
import os
from pathlib import Path

CONFESSION = "I took just wing it as a plan and lost my wallet, my keys, and one very patient friend."
LIMIT = 140


def vet(text):
    """Confessions: non-empty, capped, one line, dotted."""
    if len(text.strip()) == 0:
        raise ValueError("confession is empty")
    if len(text) > LIMIT:
        raise ValueError("confession is too long")
    if "\n" in text:
        raise ValueError("confession must be single-line")
    if text[-1] != ".":
        raise ValueError("confession must end with a period")


def output_dir():
    """Env-configured destination, defaulting to /output."""
    return Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def confess():
    vet(CONFESSION)
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")
    print(CONFESSION)


if __name__ == "__main__":
    confess()
