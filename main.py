"""Daily Solana Research Formula entry.

Writes one text to entry.txt in the output directory: a compact,
production-ready AI workflow formula for daily Solana market
research and alerting. It ingests named price, liquidity, whale
and quote sources on a fixed daily clock, scores only moves that
clear numeric multi-signal thresholds, verifies them against a
second source before alerting, routes two alert tiers with a
hash-based cooldown so nothing repeats, and survives rate
limits, stale feeds and failed runs by failing loudly instead
of silently.
"""

import os

FORMULA = "06:00 UTC daily, 4h intraday. 1 INGEST: Pyth SOL/majors price+confidence; Birdeye OHLCV/liquidity top200; Helius webhooks wallet>=$100k moves; Jupiter $10k quote slippage. 2 SCORE: flag if 1h vol>=3x7d median AND |dp|>=8%, pool liq -20%/1h, whale netflow>=$250k/4h, slippage>1.5%. 3 VERIFY: DexScreener pair age>7d, liq>=$50k, 2 sources agree else watch-only. 4 ALERT: Telegram P1 (2+ signals) instant, P2 digest hourly; dedup hash token+signal 4h, re-alert only severity up. 5 SURVIVE: 60s cache, backoff 3x, stale Pyth>30s=skip+flag, missing data=last-good+warn, run fail=heartbeat alert, daily LLM brief capped 20 calls."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
