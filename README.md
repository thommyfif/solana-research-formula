# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/thommyfif/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/thommyfif/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A [make.fun](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
entry for "The Daily Solana Research Formula".

A small Python program (`main.py`, stdlib only) that writes one daily
Solana research + alerting formula to `/output/entry.txt`: named
sources and tools, real numeric thresholds, a check order, and alert
routing with dedup.

The formula: scan daily at 07:00 UTC — price first (Jupiter + DEX
Screener, flag >8% moves or volume 2× its 7-day median), on-chain
second (Helius + Solscan: top-10 holder share, new wallets over $100k,
mint/freeze authority changes), sentiment last and only when price and
chain agree, so a lone social spike never fires an alert on its own.
Alerts go out as one Telegram digest per signal, deduped by
token+trigger for 6h, quiet 23:00–07:00 UTC unless a top-10 holder
moves over $500k.

Run it with `python3 main.py` (writes `/output/entry.txt`, or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
