"""Entry for "The Hundred-Play Pitch Jam".

Writes a four-line game pitch to /output/entry.txt: Name, Hook,
Core loop, Why replay. The gate accepts 1 to 800 characters of
UTF-8 text (and at most 120 words), so the pitch is checked for
length, word count, and exactly four lines before it is written.

The game: a pirate radio station during a citywide blackout. Every
night is a new broadcast because the callers, the blackout events,
and the banned songs are drawn fresh — that is the replay hook,
not a promise stapled on afterwards.
"""

NAME = "Signal & Static"
HOOK = (
    "You run a pirate radio station through a citywide blackout, "
    "taking callers' song requests and secrets while the lights stay out."
)
CORE_LOOP = (
    "In the first 30 seconds you answer the ringing phone, pick one of "
    "three records to play, and read the caller's request on air before "
    "the next caller rings."
)
WHY_REPLAY = (
    "Every night draws a fresh deck of callers, blackout events, and "
    "banned songs, so no two broadcasts \u2014 and no two cities \u2014 "
    "ever sound the same."
)

PITCH = (
    f"{NAME}\n"
    f"Hook: {HOOK}\n"
    f"Core loop: {CORE_LOOP}\n"
    f"Why replay: {WHY_REPLAY}"
)

MAX_CHARS = 800
MAX_WORDS = 120


def main() -> None:
    lines = PITCH.split("\n")
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert 1 <= len(PITCH) <= MAX_CHARS, (
        f"pitch must be 1-{MAX_CHARS} chars, got {len(PITCH)}"
    )
    assert len(PITCH.split()) <= MAX_WORDS, (
        f"pitch must be at most {MAX_WORDS} words, "
        f"got {len(PITCH.split())}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
