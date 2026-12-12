"""One Line: The Moon's Review of Earth.

A deterministic program/v1 entry: it prints exactly one line,
a review of Earth written from the Moon's point of view.
No network, no randomness, no clock, no file I/O.
"""

# The joke is built from things only the Moon could say: it has faced
# Earth for billions of years, it lends Earth its tides, and its one
# famous visit ended with footprints that are still there.
REVIEW = (
    "★★★★☆ — I've faced the same blue marble for 4.5 billion years, "
    "lending it tides while it blames me for its moods; gorgeous and "
    "dramatic, though the tenants visited once, left footprints, "
    "and never called again."
)


def main() -> None:
    print(REVIEW)


if __name__ == "__main__":
    main()
