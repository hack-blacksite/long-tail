"""Long-tail token scanner (paper mode, local sample data only).
Scores risk/liquidity and raises alerts. No trading, no keys, no network."""
import json
def score_token(t):
    """0-100: higher = healthier (more liquid, older, less concentrated)."""
    s=0.0; liq=t["liquidity_usd"]; vol=t["volume_24h_usd"]
    s+=30 if liq>=500000 else 22 if liq>=100000 else 12 if liq>=20000 else 3
    ratio=(vol/liq) if liq else 0
    s+=25 if ratio>=0.4 else 17 if ratio>=0.15 else 8 if ratio>=0.03 else 2
    s+=20 if t["age_days"]>=365 else 14 if t["age_days"]>=90 else 7 if t["age_days"]>=14 else 1
    s+=15 if t["top10_holder_pct"]<=25 else 10 if t["top10_holder_pct"]<=45 else 4 if t["top10_holder_pct"]<=65 else 0
    s+=10 if t["volatility_7d_pct"]<=15 else 6 if t["volatility_7d_pct"]<=35 else 2 if t["volatility_7d_pct"]<=70 else 0
    return round(s,1)
def classify(score):
    return "HEALTHY" if score>=70 else "WATCH" if score>=40 else "HIGH_RISK"
def scan(tokens):
    out=[]
    for t in tokens:
        validate_token(t); sc=score_token(t); alerts=[]
        if t["liquidity_usd"]<20000: alerts.append("low_liquidity")
        if t["top10_holder_pct"]>65: alerts.append("holder_concentration")
        if t["age_days"]<14: alerts.append("very_new_token")
        if t["volatility_7d_pct"]>70: alerts.append("extreme_volatility")
        out.append({"symbol":t["symbol"],"score":sc,"class":classify(sc),"alerts":alerts,"mode":"paper"})
    return sorted(out,key=lambda r:-r["score"])
def load_sample(path="data/sample_tokens.json"):
    with open(path,encoding="utf-8") as f: return json.load(f)

# NOCHE-2026-12-11: validación estricta + CLI sobre archivo del usuario (sin red)
import argparse, math, sys
_FIELDS=("liquidity_usd","volume_24h_usd","age_days","top10_holder_pct","volatility_7d_pct")
def validate_token(t):
    if not isinstance(t,dict) or not str(t.get("symbol","")).strip():
        raise ValueError("token needs a symbol")
    for k in _FIELDS:
        v=t.get(k)
        if not isinstance(v,(int,float)) or isinstance(v,bool) or not math.isfinite(v) or v<0:
            raise ValueError(f"{t.get('symbol')}: {k} must be a finite number >= 0")
    if t["top10_holder_pct"]>100: raise ValueError(f"{t['symbol']}: top10_holder_pct > 100")
    return t
def scan_file(path):
    with open(path,encoding="utf-8") as f: data=json.load(f)
    if not isinstance(data,list): raise ValueError("input JSON must be a list of tokens")
    return scan([validate_token(t) for t in data])
def main(argv=None):
    ap=argparse.ArgumentParser(description="Long-tail token risk scanner (paper, no network)")
    ap.add_argument("input",nargs="?",default="data/sample_tokens.json"); ap.add_argument("--json",action="store_true")
    a=ap.parse_args(argv)
    try: rows=scan_file(a.input)
    except (OSError,ValueError,json.JSONDecodeError) as e:
        print(f"error: {e}",file=sys.stderr); return 2
    if a.json: print(json.dumps(rows,indent=2))
    else:
        for r in rows: print(f"{r['symbol']:<10} {r['score']:>5} {r['class']:<10} {','.join(r['alerts']) or '-'}")
    return 0
if __name__=="__main__": raise SystemExit(main())
