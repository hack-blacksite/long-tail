import sys, unittest; sys.path.insert(0, "src")
from adapter import from_coingecko, top10_holder_pct
from scanner import scan

class TestAdapter(unittest.TestCase):
    def test_maps_and_scans(self):
        t = from_coingecko(
            {"symbol": "alpha", "liquidity_usd": 850000, "total_volume": 420000},
            age_days=400, top10_holder_pct=22, volatility_7d_pct=12)
        self.assertEqual(t["symbol"], "ALPHA")
        self.assertEqual(scan([t])[0]["class"], "HEALTHY")
    def test_missing_liquidity_fails_closed(self):
        with self.assertRaises(ValueError):
            from_coingecko({"symbol": "X", "total_volume": 1},
                           age_days=10, top10_holder_pct=10, volatility_7d_pct=10)
    def test_top10_pct(self):
        self.assertEqual(top10_holder_pct([50, 30, 20], 100), 100.0)
        self.assertEqual(top10_holder_pct([10] * 20, 200), 50.0)
        with self.assertRaises(ValueError):
            top10_holder_pct([1], 0)
if __name__ == "__main__":
    unittest.main()
