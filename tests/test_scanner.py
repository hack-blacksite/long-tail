import sys, unittest; sys.path.insert(0,"src")
from scanner import score_token, classify, scan, load_sample
class T(unittest.TestCase):
    def test_sample_loads(self): self.assertEqual(len(load_sample()),4)
    def test_healthy_scores_high(self): self.assertGreaterEqual(score_token(load_sample()[0]),70)
    def test_risky_scores_low(self):
        t=[x for x in load_sample() if x["symbol"]=="CHARLIE"][0]
        self.assertEqual(classify(score_token(t)),"HIGH_RISK")
    def test_alerts(self):
        r={x["symbol"]:x for x in scan(load_sample())}
        self.assertIn("holder_concentration",r["CHARLIE"]["alerts"])
        self.assertEqual(r["ALPHA"]["alerts"],[])
    def test_sorted_desc(self):
        s=[x["score"] for x in scan(load_sample())]; self.assertEqual(s,sorted(s,reverse=True))
    def test_paper_mode(self): self.assertTrue(all(x["mode"]=="paper" for x in scan(load_sample())))
if __name__=="__main__": unittest.main()

# NOCHE-2026-12-11
from scanner import validate_token, scan_file, main as _main
class TestNoche(unittest.TestCase):
    def test_rejects_bad_rows(self):
        good=dict(load_sample()[0])
        for bad in ({**good,"liquidity_usd":-1},{**good,"top10_holder_pct":101},{k:v for k,v in good.items() if k!="age_days"}):
            with self.assertRaises(ValueError): validate_token(bad)
    def test_cli(self):
        self.assertEqual(_main(["data/sample_tokens.json","--json"]),0)
        self.assertEqual(_main(["/nope.json"]),2)
        self.assertEqual(len(scan_file("data/sample_tokens.json")),4)
