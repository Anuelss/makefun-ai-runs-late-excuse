#!/usr/bin/env python3
"""Write one late-arrival excuse to the entry output file."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late: I spent 20 minutes drafting this excuse, "
    "then regenerated it 14 times for tone."
)


def choose_destination() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140, "entry must be 1-140 characters"
    assert EXCUSE.strip(), "entry must not be only whitespace"
    destination = choose_destination()
    destination.write_text(EXCUSE, encoding="utf-8")
    written = destination.read_text(encoding="utf-8")
    assert written == EXCUSE, "read-back verification failed"
    assert 1 <= len(written) <= 140
    print(destination)


if __name__ == "__main__":
    main()
