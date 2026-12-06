#!/usr/bin/env python3
"""Vibe Check — deterministic entry writer.

Writes one honest, funny sentence about the vibe this codebase
gives off to /output/entry.txt. No randomness, no network, no
clock reads. The entry is a fixed string.
"""

ENTRY = "Four people wrote this codebase, none of them work here anymore, and the only comment in the whole repo says 'don't touch it, it works'."

# The sentence has to earn its place against the other entries:
# not a file-name gag, but the one thing every real codebase shares —
# authors who left, and a single comment everyone is afraid to disobey.

MIN_CHARS = 1
MAX_CHARS = 199


def main() -> None:
    assert ENTRY, "entry must not be empty"
    assert ENTRY.strip(), "entry must not be only whitespace"
    length = len(ENTRY)
    assert MIN_CHARS <= length <= MAX_CHARS, (
        f"entry length {length} outside {MIN_CHARS}..{MAX_CHARS}"
    )
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing space"
    assert ENTRY.endswith("."), "entry must end with a full stop"

    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        round_tripped = f.read()
    assert round_tripped == ENTRY, "round-trip mismatch"
    assert round_tripped.encode("utf-8"), "entry must be valid UTF-8"

    print(f"wrote /output/entry.txt ({length} characters)")
    print(ENTRY)


if __name__ == "__main__":
    main()
