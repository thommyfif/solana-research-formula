#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun entry.

Writes one daily Solana research + alerting formula to
/output/entry.txt: named sources/tools, real numeric thresholds, check
order, alert routing + dedup. Stdlib only, deterministic.
"""

import os

# Antialgorithm move: the default here is "check price, check Twitter
# sentiment, alert to Telegram" — vague, source-free, no thresholds, and
# sentiment first means noise drives the day. This formula moves away by
# naming real sources (Jupiter, DEX Screener, Helius, Solscan), real
# numeric thresholds (8% move, 2x median volume, $100k wallets, $500k
# whale move), a reasoned check order (price, then on-chain, sentiment
# only last and only when the first two agree), and alert routing with
# dedup + quiet hours so the loop survives quiet Sundays and violent
# Mondays alike.
FORMULA = (
    "Daily Solana scan, 07:00 UTC. 1) Price: Jupiter + DEX Screener — "
    "SOL vs BTC, 24h volume; flag moves over 8% or volume 2x its 7-day "
    "median. 2) On-chain: Helius webhooks + Solscan — top-10 holder "
    "share, new wallets over $100k in 24h, mint/freeze authority "
    "changes. 3) Sentiment only after price and chain agree — ignore "
    "lone social spikes. Alert: one Telegram digest per signal, dedup "
    "by token+trigger for 6h, quiet 23:00-07:00 UTC unless a top-10 "
    "holder moves over $500k."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    text = FORMULA
    assert 1 <= len(text) <= 600, f"formula is {len(text)} chars, must be 1-600"
    assert text.strip(), "formula must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(path)


if __name__ == "__main__":
    main()
