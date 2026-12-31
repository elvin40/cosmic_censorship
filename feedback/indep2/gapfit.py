import json, os, numpy as np
from scipy.optimize import least_squares
def fit(c, g, n):
    i = np.argsort(g)[:n]; c = c[i]; g = g[i]; s = np.sign(c[0]-c[-1]); L = abs(c[-1]-c[0]); best = None
    for z0 in (.02, .1, .5):
        o = least_squares(lambda q: q[2]+q[1]*np.log(np.abs(s*(c[0]-c)+np.exp(q[0])))-np.log(g), [np.log(z0*L), .9, np.log(g[-1]/L**.9)]); best = o if best is None or o.cost < best.cost else best
    q = best.x; print('   n %d end %.7g exponent %.3f rate %.3f rms %.4f' % (n, c[0]+s*np.exp(q[0]), q[1], 1/q[1], np.std(best.fun)))
G = [x for x in map(json.loads, open('gap.jsonl')) if x['res'] == 'MID' and x['wid'] < 2e-8 and x['gap'] > 4e-4]; G = {x['i']: x['gap'] for x in G}; print('physical'); [fit(np.array(list(G)), np.array(list(G.values())), n) for n in (5, 7, 9)]
for F in ('s2', 's3', 's4', 's5'):
    if os.path.exists(F+'.jsonl'):
        for res in ('LO', 'MID'):
            R = {x['c']: abs(x['gap']) for x in map(json.loads, open(F+'.jsonl')) if x['w'] <= 1.1e-6 and x['w'] <= 15*x['wid'] and x['res'] == res}
            if len(R) >= 4: print(F, res); [fit(np.array(list(R)), np.array(list(R.values())), n) for n in range(4, len(R)+1)]
