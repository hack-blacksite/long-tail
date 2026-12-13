"""Long Tail demo CLI.

Default: paper mode on local sample data (no network, no keys).
Live:    COINGECKO_API_KEY=... python3 demo.py --live solana,bonk \
             --enrich enrichment.json
         Reads CoinGecko markets and scores them; still no trades.
         Refuses to run without the owner key or without explicit
         enrichment (liquidity/age/holders are never invented).
"""
import argparse
import sys

sys.path.insert(0, "src")
from scanner import load_sample, scan  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description="Long-tail token scanner (paper mode)")
    ap.add_argument("--live", metavar="IDS",
                    help="comma-separated CoinGecko ids to fetch and score")
    ap.add_argument("--enrich", metavar="FILE",
                    help="enrichment JSON {SYMBOL: {liquidity_usd, age_days, "
                         "top10_holder_pct}} (required with --live)")
    a = ap.parse_args(argv)
    if a.live:
        from live import LiveError, fetch_markets, load_enrichment, markets_to_tokens
        if not a.enrich:
            print("error: --live requires --enrich FILE "
                  "(liquidity/age/holders are never invented)", file=sys.stderr)
            return 2
        try:
            markets = fetch_markets([i.strip() for i in a.live.split(",") if i.strip()])
            tokens = markets_to_tokens(markets, load_enrichment(a.enrich))
        except (LiveError, ValueError, OSError) as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        rows, note = scan(tokens), "Live market data (CoinGecko), paper scoring: no trades."
    else:
        rows = scan(load_sample())
        note = "Paper mode: sample data only, no trades, no API calls."
    for r in rows:
        print(f"{r['symbol']:8} score={r['score']:5} {r['class']:9} "
              f"alerts={','.join(r['alerts']) or '-'}")
    print(note)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
