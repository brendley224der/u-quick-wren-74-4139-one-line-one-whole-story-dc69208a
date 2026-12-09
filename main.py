#!/usr/bin/env python3
"""One Line, One Whole Story.

Writes a single line holding a complete tiny story - a character, a turn,
and an ending that lands - to /output/entry.txt.

The line (revised from an earlier draft that opened flatly with "Mara kept
..."; the revision opens on the eleven years, so the turn and the payoff
carry more weight):

    For eleven years Mara kept her father's last voicemail; today she
    pressed delete, and finally heard the silence she'd been saving it from.

Setup: eleven years of keeping the voicemail. Turn: today she presses
delete. Ending: the silence she was saving it from - the line reframes
itself, and the thing she kept was never the message, it was the grief.
"""

import os

LINE = (
    "For eleven years Mara kept her father's last voicemail; "
    "today she pressed delete, and finally heard the silence "
    "she'd been saving it from."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
