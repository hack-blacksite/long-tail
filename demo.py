import sys; sys.path.insert(0,"src")
from scanner import load_sample, scan
for r in scan(load_sample()):
    print(f"{r['symbol']:8} score={r['score']:5} {r['class']:9} alerts={','.join(r['alerts']) or '-'}")
print("Paper mode: sample data only, no trades, no API calls.")
