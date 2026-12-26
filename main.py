"""Alarm clock excuse note entry.

The clock is not confessing. It is testifying: it rang, the owner
snoozed nine times, then blamed the clock in the group chat, so the
clock already sent the recording. Named recipient, exact count,
irreversible evidence, and a two-word closing that hands the blame
back: Ask Dave.
"""

import os

NOTE = "Dear Ms. Patel: I did ring. Dave hit snooze nine times, then blamed me in the group chat, so I sent them the recording. Ask Dave."


def main() -> None:
    assert 1 <= len(NOTE) <= 200, len(NOTE)
    assert "\n" not in NOTE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
