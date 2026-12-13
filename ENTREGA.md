# Entrega - Long Tail
## Texto de entrega (copiar/pegar)
Long Tail is a paper-mode AI agent by HACK-BLACKSITE that scans long-tail
tokens, scores liquidity and risk (0-100) and raises alerts for low
liquidity, holder concentration, new tokens and extreme volatility.
Python stdlib only, MIT, sample data and 17 tests included. Live CoinGecko fetch is implemented
fail-closed (owner key via env, enrichment file for liquidity/age/holders);
see API.md.
## Guion de video (60-90 s)
0-10s: "Long-tail tokens hide risk. This agent scores it before you act."
10-35s: Run demo: ALPHA healthy, CHARLIE high-risk with four alerts.
35-60s: Explain the five score inputs on screen.
60-80s: Show 17 tests green; stress paper mode, no trades, keys only via env.
80-90s: "Live data plugs in via CoinGecko/Solana with the owner API key."
## Faltante exacto para entrega oficial
Ingreso Google de José en Superteam + clave API propia (CoinGecko) para datos
en vivo y envio en plataforma. Sin eso: paquete local verificable, no enviado.
