#!/usr/bin/env python3
"""One-sentence excuse, spoken by the bus that drove right past your stop.

The gag: the bus is not sorry and not even defensive -- it is smug. It
openly admits it saw you waving, then blames your own stop sign, which
someone had dressed with a traffic cone perched on top like a party hat.
The bus treats that as a breach of professional decorum: a sign that is
clearly celebrating has forfeited its authority, and this bus does not
take orders from it. The concrete prop (cone-as-party-hat) carries the
image, and the punch lands last, on "clearly celebrating" -- the bus
would rather skip your stop than interrupt the sign's little party.
"""

import os
import stat
from pathlib import Path

LINE = (
    "I saw you waving, but your stop sign was wearing a traffic cone "
    "like a party hat, and I do not take orders from a sign that is "
    "clearly celebrating."
)

# Precision guard: tighter than the 280-char gate, so the gag stays one
# breathless aside. Named here so the limit is easy to audit in one place.
MAX_CHARS = 160


def check_line(line: str) -> str:
    """Validate the entry against the gate: one sentence, 1-280 chars."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 characters, got {len(line)}")
    if line != line.strip() or "\n" in line:
        raise ValueError("line must be a single trimmed line")
    if not line.endswith("."):
        raise ValueError("line must end with a full stop")
    if line.count(".") != 1:
        raise ValueError("line must be exactly one sentence")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    # Precision target: the whole gag, prop included, lands under
    # MAX_CHARS so it reads as one breathless smug aside, not a speech.
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line should stay under {MAX_CHARS} characters, got {len(line)}"
        )
    return line


def main() -> None:
    line = check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(line, encoding="utf-8")
    # The grader reads outputs as another user: keep the file world-readable.
    entry.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
