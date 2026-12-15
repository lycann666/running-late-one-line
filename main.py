#!/usr/bin/env python3
"""Write the winning one-line excuse to entry.txt."""

import os
from pathlib import Path

LINE = "I was trapped in my own hoodie for eleven minutes and emerged legally a different person."


def validate(line: str) -> None:
    """Enforce the entry gate: UTF-8, 1-200 characters, exactly one line."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    line.encode("utf-8")  # raises if not UTF-8 encodable


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output
    return Path(__file__).resolve().parent / "output"


def verify_round_trip(target: Path, expected: str) -> None:
    """Read entry.txt back and confirm it holds exactly the winning line."""
    written = target.read_text(encoding="utf-8")
    if written != expected + "\n":
        raise RuntimeError(f"round-trip mismatch in {target}: {written!r}")
    lines = written.splitlines()
    if len(lines) != 1:
        raise RuntimeError(f"entry.txt must hold one line, found {len(lines)}")
    validate(lines[0])


def main() -> None:
    validate(LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    verify_round_trip(target, LINE)
    print(f"Wrote and verified {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()
