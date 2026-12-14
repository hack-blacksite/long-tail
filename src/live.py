"""Live CoinGecko fetch (stdlib urllib), fail-closed.

Paper mode still: this only *reads* market data and scores it. No trades,
no wallet, no signing. The owner's key comes from the environment
(COINGECKO_API_KEY) and is never stored in the repo.

Honest data contract: CoinGecko /coins/markets provides symbol,
total_volume and 7d price change. It does NOT provide pool liquidity,
token age or holder concentration, and this module refuses to invent
them: those three fields must come from an explicit enrichment file
(JSON: {symbol: {liquidity_usd, age_days, top10_holder_pct}}) produced
from the Solana/onchain side. Missing enrichment -> ValueError naming
the token. Missing key -> LiveError before any network call.
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request

try:
    from .adapter import from_coingecko
except ImportError:  # direct script / tests adjusting sys.path
    from adapter import from_coingecko

DEFAULT_BASE = "https://api.coingecko.com/api/v3"


class LiveError(RuntimeError):
    pass


def fetch_markets(ids, *, api_key=None, base_url=None, timeout=15, opener=None):
    """GET /coins/markets for the given CoinGecko ids. Returns list[dict]."""
    key = api_key if api_key is not None else os.environ.get("COINGECKO_API_KEY", "")
    if not key:
        raise LiveError(
            "COINGECKO_API_KEY is not set; live fetch refused (paper mode). "
            "Set the owner key in the environment, never in the repo.")
    if not ids:
        raise LiveError("no CoinGecko ids given")
    base = (base_url or os.environ.get("COINGECKO_BASE_URL") or DEFAULT_BASE).rstrip("/")
    query = urllib.parse.urlencode({
        "vs_currency": "usd",
        "ids": ",".join(ids),
        "price_change_percentage": "7d",
    })
    req = urllib.request.Request(
        f"{base}/coins/markets?{query}",
        headers={"x-cg-demo-api-key": key, "accept": "application/json",
                 "user-agent": "long-tail-scanner/1.0 (paper mode)"})
    open_fn = opener or urllib.request.urlopen
    try:
        with open_fn(req, timeout=timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise LiveError(f"CoinGecko HTTP {e.code}; fetch refused, no data invented") from e
    except (urllib.error.URLError, TimeoutError, ValueError) as e:
        raise LiveError(f"CoinGecko fetch failed ({e}); no data invented") from e
    if not isinstance(payload, list) or not payload:
        raise LiveError("CoinGecko returned no market rows; refusing to score nothing")
    return payload


def markets_to_tokens(markets, enrichment):
    """Merge market rows with explicit enrichment; fail-closed per token."""
    tokens = []
    for m in markets:
        symbol = str(m.get("symbol", "")).upper()
        extra = (enrichment or {}).get(symbol)
        if not isinstance(extra, dict):
            raise ValueError(
                f"{symbol or '?'}: enrichment missing "
                "(liquidity_usd, age_days, top10_holder_pct must be supplied "
                "explicitly; they are never invented)")
        change_7d = m.get("price_change_percentage_7d_in_currency")
        if not isinstance(change_7d, (int, float)) or isinstance(change_7d, bool):
            raise ValueError(f"{symbol}: 7d price change missing from market row")
        tokens.append(from_coingecko(
            {"symbol": symbol,
             "liquidity_usd": extra.get("liquidity_usd"),
             "total_volume": m.get("total_volume")},
            age_days=extra.get("age_days"),
            top10_holder_pct=extra.get("top10_holder_pct"),
            volatility_7d_pct=abs(float(change_7d))))
    return tokens


def load_enrichment(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("enrichment JSON must be an object keyed by symbol")
    return {str(k).upper(): v for k, v in data.items()}
