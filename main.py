"""Entry for the day-three agent status update contest.

A single deadpan sentence reports on a five-minute task that has
stretched into day three. The program stores that sentence in
entry.txt under MAKEFUN_OUTPUT_DIR, falling back to /output, and
writes the characters exactly, adding no newline at the end.
"""

from os import environ
from pathlib import Path

MAX_LINE_LENGTH = 160
RESULT_FILE_NAME = "entry.txt"
FALLBACK_DIRECTORY = "/output"

HEADER = "Day 3"
TASK_REPORT = "the five-minute task took five minutes"
TIME_ACCOUNT = "the other two days and fifty-five minutes went to four drafts of 'almost there.'"
STATUS_LINE = f"{HEADER}: {TASK_REPORT}; {TIME_ACCOUNT}"


def locate_result_file() -> Path:
    base = environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIRECTORY
    return Path(base) / RESULT_FILE_NAME


def validate_line(candidate: str) -> None:
    stripped = candidate.strip()
    if stripped == "":
        raise ValueError("status line must contain visible text")
    if len(candidate) > MAX_LINE_LENGTH:
        raise ValueError("status line is longer than the gate allows")


def store_line(target: Path, payload: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload.encode("utf-8"))


def execute() -> None:
    validate_line(STATUS_LINE)
    store_line(locate_result_file(), STATUS_LINE)


if __name__ == '__main__':
    execute()
