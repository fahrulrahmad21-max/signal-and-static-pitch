"""Entry for "The Hundred-Play Pitch Jam".

Writes a four-line game pitch to /output/entry.txt: Name, Hook,
Core loop, Why replay. The gate accepts 1 to 800 characters of
UTF-8 text (and at most 120 words).
"""

PITCH = """Signal & Static
Hook: You run a pirate radio station through a citywide blackout, taking callers' song requests and secrets while the lights stay out.
Core loop: In the first 30 seconds you answer the ringing phone, pick one of three records to play, and read the caller's request on air before the next caller rings.
Why replay: Every night draws a fresh deck of callers, blackout events, and banned songs, so no two broadcasts — and no two cities — ever sound the same."""

MAX_CHARS = 800


def main():
    assert 1 <= len(PITCH) <= MAX_CHARS
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
