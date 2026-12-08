"""Daily Solana research formula, option five."""

from pathlib import Path

SELECTED_FORMULA = (
    "ALERT RULE FIRST, DATA SECOND: decide what would change your mind today (e.g. SOL close above X, fees doubling, stablecoin outflow over $50M), then collect only the data that tests those triggers: price, priority fees, bridge flows, DEX volume. Check at 06:00 and 18:00 UTC; message only on trigger, with trigger, value, and last three readings. Everything else is a weekly digest, never a daily interruption."
)


def chosen_text() -> str:
    """Return the formula exactly as Sappo selected it."""
    return SELECTED_FORMULA


def checked_text() -> str:
    candidate = chosen_text().strip()
    if not 1 <= len(candidate) <= 600:
        raise ValueError("formula must contain 1 to 600 characters")
    return candidate


def write_entry() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(checked_text(), encoding="utf-8")


if __name__ == "__main__":
    write_entry()
