"""next batch of c values for a stage: python a3.py file base res tol wid nmax halfwidth c1 c2 ...  (jump location predicted from finished lines)"""
import json, sys, numpy as np
F, base, res = sys.argv[1:4]; tol, wid, nmax, hw = map(float, sys.argv[4:8]); C = list(map(float, sys.argv[8:]))
R = [r for r in map(json.loads, open(F)) if r['name'] == base and r['w'] < 1.1e-6 and r['w'] <= r['wid']]; c0 = np.mean(C)
R = sorted(R, key=lambda r: abs(r['c']-c0)); R = R[:4]; x = np.array([r['c']-c0 for r in R]); d = len(R)-1; s = abs(x).max() or 1
pb = np.polyfit(x/s, [r['b'] for r in R], d); pa = np.polyfit(x/s, [r['a1'] for r in R], d)
sg = int(open(base+'.sg').read()) if __import__('os').path.exists(base+'.sg') else 1
print(json.dumps([[base, c, float(np.polyval(pb, (c-c0)/s))-hw, float(np.polyval(pb, (c-c0)/s))+hw, res, float(np.polyval(pa, (c-c0)/s)), hw, tol, sg, wid, int(nmax)] for c in C]))
