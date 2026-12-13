# API adapter + live fetch — built & tested fail-closed (2026-12-13: 17/17)

Re-verificado 2026-12-13: **17/17 tests OK** (8 scanner/CLI + 3 adapter + 6 live mock),
demo exit 0. No API key exists in this package and no network calls are made.

## What exists now (`src/adapter.py`, tested in `tests/test_adapter.py`)
- `from_coingecko(market, age_days=, top10_holder_pct=, volatility_7d_pct=)`
  → scanner token dict. Maps `symbol` (upper), `liquidity_usd`,
  `volume_24h_usd` (or `total_volume`). Fail-closed: missing liquidity or
  any invalid field raises `ValueError` — no invented values, no proxy.
- `top10_holder_pct(holder_amounts, total_supply)` → % held by 10 largest
  holders (Solana holder list side). Fail-closed on supply ≤ 0.

## Exact remaining wiring (owner accounts only, in José's Chrome)
1. CoinGecko account/API key of José → env `COINGECKO_API_KEY` outside repo
   (never in code/Git). Confirm live response field names against the
   provider docs with the key before writing the fetch function.
2. Solana RPC endpoint of José → env `SOLANA_RPC_URL` outside repo; holder
   list + mint age feed `top10_holder_pct` / `age_days`.
3. DONE 2026-12-13: fetch step implemented in `src/live.py` (stdlib urllib,
   `x-cg-demo-api-key` header, timeout, HTTP/empty-payload fail-closed,
   6 mock tests in tests/test_live.py). Still required before claiming
   "live data": run it once with the owner key + real enrichment and
   capture the output.
4. Superteam submission: José Google sign-in on the platform; paste
   ENTREGA.md text + repo/video URLs only once they really exist.
