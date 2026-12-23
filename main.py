#!/usr/bin/env python3
"""The elevator explains itself: one first-person line, <=160 chars.

Candidate lines, scored scene / voice / ending twist (each /5):
1. "I needed a break, so I stopped."                      0/1/0 generic
2. "I stopped between floors because someone on 6
    microwaves fish at 8 a.m. and I refuse to open."      5/4/3 vivid grudge
3. "The man from 7 pressed every button again, so I
    stopped to let him sit with his choices."             5/5/4 strong
4. "I am not stuck; I am holding a meeting about the
    man who holds my door for one loose balloon."         4/4/4 funny image
5. "Floor 13 does not exist, and frankly neither do I
    until the kid stops licking my buttons."              4/3/4 gross, specific
6. "I stopped because the woman from 9 sings to my
    camera and I needed one verse of privacy."            4/4/3 sweet, soft
7. "Between 4 and 5 is the only floor where nobody
    asks me to hold the door for a sofa."                 4/4/4 strong
8. "I stopped between 4 and 5 because the man from 7
    pressed every button again, and I wanted him alone
    with his choices and his reflection."                 5/5/5 winner

Winner (8): a specific repeat offender, a specific spot with no
doors, and the reflection twist at the very end turns a petty
punishment into a tiny moral sentence the elevator is proud of.
No title, no surrounding quotes, no explanation after the line.
"""
import os

LINE = (
    "I stopped between 4 and 5 because the man from 7 pressed every "
    "button again, and I wanted him alone with his choices and his "
    "reflection."
)
LIMIT = 160


def main():
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    assert not (LINE.startswith('"') and LINE.endswith('"'))
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {out}")


if __name__ == "__main__":
    main()
