# Long Tail - AI Agent for long-tail token scanning (paper mode)
By HACK-BLACKSITE. MIT. Python 3 stdlib only, no keys, no network.
Scans long-tail Solana-ecosystem tokens from local sample data, scores
liquidity / volume / age / holder concentration / volatility (0-100),
classifies HEALTHY / WATCH / HIGH_RISK and raises alerts. No trading.
Run: `python3 demo.py` - Tests: `python3 -m unittest discover -s tests -v`
11 tests. See API.md + src/adapter.py: offline, fail-closed mapping from CoinGecko/Solana payloads (fetch NOT connected, no key).
## ES
Agente en modo papel que escanea tokens de cola larga con datos locales de
ejemplo, puntua riesgo/liquidez y genera alertas. Sin operaciones ni claves.

Live demo (static, GitHub Pages ready): open `index.html`.
Configuration template: `.env.example` (`COINGECKO_API_KEY`, `SOLANA_RPC_URL`) — owner keys stay outside the repo; live fetch is not connected until the owner key is supplied and verified.
