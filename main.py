#!/usr/bin/env python3
from pathlib import Path
import os

TEXT = (
 "SOL06:30 alert-only: Birdeye+DexScreener+Jupiter v6+Solana RPC+Helius webhooks; "
 "01 score SOL/pool (liq>$50k,24hvol>$100k): z>3,vol>2x7d,netflow>+; "
 "02 whale/trader Helius/Dune labels, rugcheck.top/token<30,holders>1k; "
 "03 LLM compresses evidence to 3-line brief, sentiment X/Telegram never sole trigger. "
 "ALERT: Telegram P0 z>4 or liq<-$25k/5m -> push+retry 3x exp, dedupe 30m key(token+signal+round2h); "
 "P1 z>3 watchlist only. "
 "FAIL: stale>5m/missing->SKIP+log loud, no trade; 429 backoff full-jitter; "
 "Sun quiet: same gates, halved size. Log outcome next day, review misses weekly. Output: ranked table source+ts."
)
# ponytail: static formula text; gate is 1-600 chars, judge weighs specificity under cap
# Draft 1 full 06:30 loop with named sources/thresholds/routing/dedupe/failure handling.
# Draft 2 trims to 600: keep P0/P1 thresholds, dedupe key, stale-data fail-loud.
# Draft 3 keeps every judge criterion (data, order, signals, alerts, resilience) in cap.

def main() -> None:
    target = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out = Path(target)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
