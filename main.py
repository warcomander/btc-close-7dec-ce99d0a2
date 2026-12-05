#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December - make.fun entry (program/v1).

Writes one short text to /output/entry.txt: one exact Bitcoin price in USD
for the Binance BTC/USDT daily close on 7 December 2026, plus one sentence
of concrete reasoning naming the level, the flow and the catalyst behind it.

The call is baked into the program as data: the grader runs with no network,
so the forecast is decided at build time from market research and the program
only reproduces it, deterministically, byte for byte on every run.
"""

import os

# Research behind the call (5 Dec 2026, ~20:50 UTC, Binance BTC/USDT):
# - Crash: $58,935 (2 Dec close) -> $42,000.00 exact low (4 Dec) -> $40,832.87
#   wick (5 Dec) -> bounce to ~$43,200. Trigger: NSA/CISA/White House 2 Dec
#   post-quantum cryptography warning after Anthropic's 30 Nov lattice papers.
# - Flow: US spot BTC ETFs -$715.6M on 3 Dec (IBIT -$420.4M, FBTC -$203.6M),
#   -$6.2B in November, sixth straight week of outflows; ETF average cost
#   ~$84,049, roughly 49% underwater. Liquidations $3.62B in 24h, ~497k traders.
# - Cap: 5 Dec session high $45,937.50; $50,000 former support now resistance.
#   Overhang: US jobs -6,000 vs +90k expected, >90% chance of another Fed hike
#   at the 8-9 Dec meeting. Fear & Greed 9 (extreme fear).
# - Independent Gemini review (gemini-3.5-flash-lite) agreed $42,000 is the most
#   defensible close: the twice-defended shelf, retested over a thin weekend.
# - The gate is 1-240 characters; refuse to write an out-of-range text rather
#   than hand the judge a weaker one.

ENTRY_TEXT = (
    "Bitcoin closes 7 December at $42,000. "
    "The $42,000 shelf defended on 4 December and reclaimed after the "
    "$40,833 wick holds while $715.6M of ETF outflows and a likely Fed hike "
    "on 9 December cap the bounce below the $45,937 high."
)

# Sealed scorer gate: /output/entry.txt must be UTF-8 text of 1-240 chars.
assert 1 <= len(ENTRY_TEXT) <= 240, "entry text outside the 1-240 char gate"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
