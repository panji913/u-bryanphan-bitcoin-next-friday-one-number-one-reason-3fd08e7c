"""Write one Bitcoin price call for next Friday to entry.txt.

The line carries a single exact USD number and the one reason behind it:
December spot-ETF outflows landing in thin pre-holiday order books.
"""

import os

ENTRY = (
    "Bitcoin next Friday, Dec 18: $45,840. ETF outflows into thin "
    "pre-holiday books make tax-loss sellers the marginal price-setter; "
    "no dip bid underneath."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
