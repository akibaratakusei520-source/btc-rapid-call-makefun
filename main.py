#!/usr/bin/env python3
"""Rapid BTC Call Sprint (make.fun u-anii-rapid-btc-call-sprint-5befcdb8).

Writes one committed line (<=160 chars) calling where Bitcoin goes next
to /output/entry.txt.

Grounding (checked 2026-12-05 ~01:34 UTC, CoinGecko hourly):
BTC $43,991, -16.2% in 24h, 24h range $43,991-$52,518. The last six
hourly closes stair-stepped lower every hour (48,711 -> 48,011 ->
45,979 -> 45,365 -> 44,029 -> 43,991): the drop below $46,000 found no
bid, it found more sellers. Call: continuation down to $41,500, the
next round level under the broken $44k shelf, within 48 hours.
"""
import os

MAX_CHARS = 160  # sealed gate: /output/entry.txt must be 1-160 UTF-8 chars

CALL = (
    "BTC slides to $41,500 in 48 hours: hourly closes stair-stepped "
    "$52,518 to $43,991, each hour lower, and the -16% flush keeps "
    "finding sellers, not buyers."
)

def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    text = CALL.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"call is {len(text)} chars, cap is {MAX_CHARS}"
    assert text == text.strip() and "\n" not in text, "call must be one line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
