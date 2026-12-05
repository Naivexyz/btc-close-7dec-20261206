#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026.

Writes exactly two things to $MAKEFUN_OUTPUT_DIR/entry.txt:
one exact BTC/USD daily-close price and one sentence of reasoning.
No network, no secrets, no dependencies.
"""

import os

# Price call, fixed at build time from Binance BTC/USDT data checked
# 2026-12-06 ~04:53 CST (data-api.binance.vision):
#   spot $43,227.82; Dec 5 close $43,222.41 (low $40,832.87);
#   Dec 4 close $45,500.00; market average cost ~$52,500 broken.
# $44,361 is the midpoint of the Dec 5 close ($43,222) and the
# Dec 4 close ($45,500): the bounce from the Dec 5 low stalls
# under the Dec 4 close while sellers defend the broken $52,500 level.
PRICE_USD = 44361

REASONING = (
    "Bitcoin settles at the midpoint between the $43,222 December 5 close "
    "and the $45,500 December 4 close, as the bounce off the $40,833 low "
    "stalls under the December 4 close while sellers defend the broken "
    "$52,500 average-cost level."
)

ENTRY_TEXT = f"${PRICE_USD:,}. {REASONING}"


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
