"""Daily Solana Research Formula entry.

Writes one text to entry.txt in the output directory: a compact,
production-ready AI workflow formula for daily Solana market
research and alerting. It sizes exposure by a 30-day DEX-volume
regime, pulls the top-200 liquidity universe from Pyth, Birdeye,
Helius, Jupiter and Binance on a 30-minute clock, scores moves
against same-hour 30-day baselines in DuckDB, kills illiquid or
concentrated tokens outright, and fires a P1 only when two of
four signal families confirm twice with token-level evidence.
Alerts carry trigger, stop and position size, dedup for four
hours, and the pipeline survives rate limits, stale feeds and
dead sources by failing loudly; Friday retunes any rule whose
precision drops below one in three.
"""

import os

FORMULA = "0640Z/30m-22 1 REGIME DEXvol pct30d +20%<p40 -20%>p85; SOL-5%=hold 2 PULL top200liq PythSOL conf rej60s|>.4%, Birdeye OHLCV/liq,Helius swap/top10/auth/stbl Jupiter,Binance fund; B/JΔ>1% quarantine 3 samehr z30d DuckDB. VETO liq<$50k top10>35% mint/frz impact$10k>2%. 4 P1 2/4x2 incl vol|net volz2.5+3%/1h,net10k 3+wal,stblflowz2,Bfund flip|>.05%/8h; liq-20%=P1. 5 P1 TG+PagerDuty[trig|evid|stop-5%|2%NAV], 1sig=P2 18:00 dedup mint+sig4h+1z,cap5 topz,over>dig 6 Haiku JSON temp0 cite5 rulesfire,fail>raw 7 5rps $5/d 429 1/2/4s+jit QuickNode fb stale15m=off deadman,2+down pg,grade+10%24h Fri retune1/3"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
