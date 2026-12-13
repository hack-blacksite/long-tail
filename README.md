# Long Tail - AI Agent for long-tail token scanning (paper mode)
By HACK-BLACKSITE. MIT. Python 3 stdlib only, no keys, no network.
Scans long-tail Solana-ecosystem tokens from local sample data, scores
liquidity / volume / age / holder concentration / volatility (0-100),
classifies HEALTHY / WATCH / HIGH_RISK and raises alerts. No trading.
Run: `python3 demo.py` - Tests: `python3 -m unittest discover -s tests -v`
17 tests. Live fetch implemented in src/live.py (stdlib urllib, fail-closed):
`COINGECKO_API_KEY=... python3 demo.py --live solana,bonk --enrich data/enrichment.example.json`
Without the owner key it refuses before any network call; liquidity/age/holder
concentration are never invented (explicit enrichment file required). See API.md.
## ES
Agente en modo papel que escanea tokens de cola larga con datos locales de
ejemplo, puntua riesgo/liquidez y genera alertas. Sin operaciones ni claves.

Live demo (static, GitHub Pages ready): open `index.html`.
Configuration template: `.env.example` (`COINGECKO_API_KEY`, `SOLANA_RPC_URL`) — owner keys stay outside the repo; live fetch runs only with the owner key supplied in the environment.
