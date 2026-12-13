import io, json, sys, unittest, urllib.error
sys.path.insert(0, "src")
from live import LiveError, fetch_markets, markets_to_tokens
from scanner import scan

MARKET = [{"symbol": "alpha", "total_volume": 420000,
           "price_change_percentage_7d_in_currency": -12.0}]
ENRICH = {"ALPHA": {"liquidity_usd": 850000, "age_days": 400,
                    "top10_holder_pct": 22}}


class FakeResp(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): self.close()


def opener_ok(req, timeout=None):
    assert req.headers.get("X-cg-demo-api-key") == "test-key"
    assert "coins/markets" in req.full_url and "ids=alpha" in req.full_url
    return FakeResp(json.dumps(MARKET).encode())


class TestLive(unittest.TestCase):
    def test_missing_key_refuses_before_network(self):
        def boom(req, timeout=None): raise AssertionError("network called")
        with self.assertRaises(LiveError):
            fetch_markets(["alpha"], api_key="", opener=boom)

    def test_fetch_and_score(self):
        rows = fetch_markets(["alpha"], api_key="test-key", opener=opener_ok)
        tokens = markets_to_tokens(rows, ENRICH)
        self.assertEqual(tokens[0]["volatility_7d_pct"], 12.0)
        self.assertEqual(scan(tokens)[0]["class"], "HEALTHY")

    def test_missing_enrichment_fails_closed(self):
        with self.assertRaises(ValueError):
            markets_to_tokens(MARKET, {})

    def test_missing_7d_change_fails_closed(self):
        bad = [{"symbol": "alpha", "total_volume": 1}]
        with self.assertRaises(ValueError):
            markets_to_tokens(bad, ENRICH)

    def test_http_error_fails_closed(self):
        def opener_429(req, timeout=None):
            raise urllib.error.HTTPError(req.full_url, 429, "rate", None, None)
        with self.assertRaises(LiveError):
            fetch_markets(["alpha"], api_key="k", opener=opener_429)

    def test_empty_payload_refused(self):
        with self.assertRaises(LiveError):
            fetch_markets(["alpha"], api_key="k",
                          opener=lambda req, timeout=None: FakeResp(b"[]"))


if __name__ == "__main__":
    unittest.main()
