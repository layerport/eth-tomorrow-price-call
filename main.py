#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — make.fun bounty entry.

Writes a single sharp ETH price call for the next trading day
(10 December 2026) to $MAKEFUN_OUTPUT_DIR/entry.txt.

The call was set from the live ETH/USD price of $1,430.76 observed on
9 December 2026 at 00:07 UTC (CoinGecko simple price): long, with the
invalidation level $1,375.00 placed about 3.9% below that price, so a
trade at that level genuinely disproves the call. The level is baked
in here as a literal; this program is fully deterministic and uses
no network, no clock and no randomness.
"""

import os
import stat
import sys

# The entry: one direction (long), one checkable catalyst (a net-inflow
# day for US spot ETH ETFs, verifiable after the fact), and one exact
# invalidation price ($1,375.00). Two sentences, 119 characters.
ENTRY = (
    "Long ETH for tomorrow: US spot ETH ETFs log a net-inflow day "
    "and ETH reclaims $1,450. "
    "Wrong if ETH trades at $1,375.00."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the entry text: UTF-8, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
