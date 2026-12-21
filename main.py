"""One line, one call: Bitcoin over AI stocks for the next year.

The bet is abundance against scarcity. New AI rivals keep arriving
to compete margins down, while Bitcoin's hard cap means ETF and
treasury demand presses on supply that cannot expand to meet it.
"""

import os
from pathlib import Path

# The call names both sides, picks a winner, gives the timeframe,
# and states the mechanism in a single sentence.
LINE = (
    "Bitcoin will beat AI stocks over the next 12 months: "
    "AI margins face endless new rivals, but nobody can mint a "
    "21-million-and-first coin for ETF and treasury demand to chase."
)


def output_path() -> Path:
    """Return the grader path, or a local override for testing."""
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> None:
    """Write the single-line entry as UTF-8 text."""
    if not 1 <= len(LINE) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(LINE)}")
    if "AI stocks" not in LINE or "Bitcoin" not in LINE:
        raise ValueError("entry must name both AI stocks and Bitcoin")

    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        # Local machines may not allow creating /output; fall back
        # beside this file so a manual run still shows the result.
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(LINE, encoding="utf-8")
        print(fallback)
        return
    print(target)


if __name__ == "__main__":
    main()
