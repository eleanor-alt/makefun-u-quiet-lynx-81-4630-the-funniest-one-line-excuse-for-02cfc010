#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt.

Angle: smart-home / transit technology betrayal. Two specific failures
beat a generic 'traffic was bad': a lock that forgets its owner's face,
then a bus app whose '2 min away' lasts 38 minutes. The dry two-word
verdict at the end is the punchline, and the whole line stays safely
under the 120-character gate even counting the trailing newline.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my smart lock forgot my face, then my bus app "
    "said '2 min away' for 38 minutes. Both lied."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    assert "\n" not in EXCUSE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
