"""Write the one-number, one-reason BTC call to /output/entry.txt."""

import os

ENTRY = (
    "$49,640 on Friday, December 18: CFTC net shorts and extreme fear "
    "after reclaiming $48K invite forced short-covering into thin "
    "pre-holiday liquidity."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
