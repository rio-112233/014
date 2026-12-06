#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026 (Binance BTC/USDT daily close).

Call (researched 6 Dec 2026, ~12:35 UTC): BTC crashed to $40,833 on Saturday
5 Dec — its lowest since January 2024 — on quantum-computing fears and forced
liquidations, then violently reclaimed $44,000, trading up to $46,500 intraday
on 6 Dec. The deliberate call is a reclaim of the 4 December daily close
($45,500, also the 5 December open): dip buyers defend the breakdown level
after the capitulation wick, and the rebound holds above $44,000.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $45,500. "
    "Buyers reclaim the 4 December close after Saturday's capitulation wick "
    "to the lowest since January 2024, with dip buyers defending the "
    "breakdown level on heavy liquidation volume."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
