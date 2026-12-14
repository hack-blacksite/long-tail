"""Offline adapter: maps provider payloads to scanner token dicts.

No network, no keys in code. The owner supplies credentials via env vars
(COINGECKO_API_KEY, SOLANA_RPC_URL) outside the repo; the fetch step is
intentionally NOT implemented here until the owner account/key exists and
the provider response shape is confirmed against the live docs. Mapping
is fail-closed: any missing/invalid field raises ValueError instead of
inventing a value.
"""
try:
    from .scanner import validate_token
except ImportError:  # direct script / tests adjusting sys.path
    from scanner import validate_token

def from_coingecko(market, *, age_days, top10_holder_pct, volatility_7d_pct):
    """market: dict with symbol, liquidity_usd (or total_volume proxy is
    NOT accepted), volume_24h_usd. Age/holders/volatility come from the
    Solana side / price history and must be passed explicitly."""
    if not isinstance(market, dict):
        raise ValueError("market payload must be a dict")
    token = {
        "symbol": str(market.get("symbol", "")).upper(),
        "liquidity_usd": market.get("liquidity_usd"),
        "volume_24h_usd": market.get("volume_24h_usd", market.get("total_volume")),
        "age_days": age_days,
        "top10_holder_pct": top10_holder_pct,
        "volatility_7d_pct": volatility_7d_pct,
    }
    return validate_token(token)

def top10_holder_pct(holder_amounts, total_supply):
    """holder_amounts: iterable of balances (largest first or any order).
    Returns % held by the 10 largest. Fail-closed on bad supply."""
    if not isinstance(total_supply, (int, float)) or isinstance(total_supply, bool) or total_supply <= 0:
        raise ValueError("total_supply must be > 0")
    amounts = sorted((float(a) for a in holder_amounts), reverse=True)
    if any(a < 0 for a in amounts):
        raise ValueError("holder amounts must be >= 0")
    return round(100.0 * sum(amounts[:10]) / float(total_supply), 4)
