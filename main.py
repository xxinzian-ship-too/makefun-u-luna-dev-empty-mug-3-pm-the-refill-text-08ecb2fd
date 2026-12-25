"""Empty Mug, 3 PM: The Refill Text.

A short message written as if the empty desk mug itself were texting
its owner at three in the afternoon.  The joke rests on three beats:
the mug introducing itself, the rival water bottle getting ideas, and
the promise to keep the four o'clock slump secret.  This script checks
the line against the bounty gate and writes it to ``entry.txt``.
"""

from pathlib import Path

# The exact submission line, kept lowercase to feel like a real text
# message rather than a polished slogan.
MUG_MESSAGE = (
    "hi. it's your mug. 3pm, still empty, and the water bottle is "
    "getting ideas. refill me and i'll keep your 4pm slump between us."
)

# Bounty gate: the text must stay under 159 characters.
CHARACTER_CAP = 159
EXPECTED_LINES = 1

# Story beats that must survive any future edit.
REQUIRED_BEATS = (
    "your mug",
    "3pm",
    "water bottle",
    "refill me",
    "4pm slump",
)


def count_lines(message: str) -> int:
    """Count physical lines, treating empty text as zero lines."""
    return message.count("\n") + 1 if message else 0


def ensure_within_cap(message: str) -> None:
    """Fail loudly if the message is empty or over the cap."""
    if not message.strip():
        raise ValueError("message is empty")
    if len(message) > CHARACTER_CAP:
        raise ValueError(
            f"message is {len(message)} chars, cap is {CHARACTER_CAP}"
        )


def ensure_single_line(message: str) -> None:
    """A text message entry must arrive as one unbroken line."""
    if count_lines(message) != EXPECTED_LINES:
        raise ValueError("message must be exactly one line")
    if message != message.strip():
        raise ValueError("message has leading or trailing whitespace")
    if "  " in message:
        raise ValueError("message contains a double space")


def ensure_beats_present(message: str) -> None:
    """Confirm the mug, the bottle and the slump are all mentioned."""
    absent = [beat for beat in REQUIRED_BEATS if beat not in message]
    if absent:
        raise ValueError(f"message is missing beats: {absent}")


def run_gate(message: str) -> str:
    """Apply every gate check in order and return the message."""
    ensure_within_cap(message)
    ensure_single_line(message)
    ensure_beats_present(message)
    return message


def entry_file() -> Path:
    """Resolve ``entry.txt`` beside this script, wherever it runs."""
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    message = run_gate(MUG_MESSAGE)
    destination = entry_file()
    destination.write_text(message + "\n", encoding="utf-8")
    print(message)
    print(f"wrote {destination} ({len(message)}/{CHARACTER_CAP} chars, 1 line)")


if __name__ == "__main__":
    main()
