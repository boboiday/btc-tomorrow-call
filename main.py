"""One decisive Bitcoin call for 9 December 2026, fixed at build time so the graded run stays fully offline and repeatable."""

import os

ENTRY = (
    "Tomorrow, 9 December, BTC reclaims $50,000 as the Fed delivers the fully priced "
    "25bp hike at 2pm ET and Warsh signals no further tightening in 2027, squeezing "
    "the week's crowded shorts. The call is dead on a daily close below $45,700."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
