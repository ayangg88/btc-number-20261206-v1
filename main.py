"""Call BTC/USD at $43,655 for 00:00 UTC, 8 Dec 2026.

A 61.8% retracement of the $45,275-to-$41,034 drop suggests a rebound
that stalls as short-covering meets sellers at the week's breakdown.
"""

from pathlib import Path


WINNING_LINE = "BTC/USD $43,655 at 00:00 UTC, 8 Dec. The $45,275-to-$41,034 drop is $4,241, and a 61.8% retracement of it lands at $43,655, where short-covering stalls against sellers defending the week's breakdown."


def main() -> None:
    """Write the exact UTF-8 entry without a trailing newline."""
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(WINNING_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
