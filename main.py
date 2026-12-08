#!/usr/bin/env python3
"""Emit the committed BTC price call for the hamsyh bounty entry.

The grader reads one file, entry.txt, from the output directory. This
program assembles the call from its two sentences — the price path with
its catalyst, then the invalidation line — and writes the result as
plain UTF-8 with nothing appended.
"""

import os
from pathlib import Path

# Sentence one: the path (break $48,750, close $50,200) and why it happens
# (shorts parked above the high covering into the $50,000 round number).
PATH_SENTENCE = (
    "Tomorrow BTC pushes through $48,750 and closes at $50,200 as shorts "
    "stacked above that high cover into the $50,000 round number."
)

# Sentence two: the single condition that kills the call.
INVALIDATION_SENTENCE = "The call is dead on a 4-hour close below $45,800."


def compose_call() -> str:
    """Join the two sentences into the exact graded text."""
    return PATH_SENTENCE + " " + INVALIDATION_SENTENCE


# The graded entry is a fixed 178-character ASCII-safe UTF-8 string.
# Guard the constants so an accidental edit fails loudly instead of
# silently shipping a different call.
EXPECTED_LENGTH = 178


def sanity_check(text: str) -> None:
    """Raise if the composed call drifts from its committed form."""
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            f"call length {len(text)} != expected {EXPECTED_LENGTH}"
        )
    # Must round-trip through UTF-8 without loss or stray whitespace.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("call does not survive a UTF-8 round-trip")
    if text != text.strip() or "  " in text:
        raise ValueError("call carries stray whitespace")
    for marker in ("$48,750", "$50,200", "$45,800"):
        if marker not in text:
            raise ValueError(f"call is missing level {marker}")


def emit(text: str) -> Path:
    """Write `text` to entry.txt inside the chosen output directory."""
    target_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = target_dir / "entry.txt"
    destination.write_text(text, encoding="utf-8")
    return destination


def verify_written(destination: Path, expected: str) -> None:
    """Read the file back and confirm it holds exactly `expected`.

    Byte-level comparison catches newline translation, truncation, or a
    partial write before the grader ever sees the file.
    """
    on_disk = destination.read_bytes()
    if on_disk != expected.encode("utf-8"):
        raise OSError(
            f"{destination} holds {len(on_disk)} bytes, "
            f"expected {len(expected.encode('utf-8'))}"
        )


def run() -> None:
    call = compose_call()
    sanity_check(call)
    written_to = emit(call)
    verify_written(written_to, call)


if __name__ == "__main__":
    run()
