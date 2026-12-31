"""gap law with a log-periodic term of period H = 3.848 in log(gap)"""
import json, os, numpy as np
from scipy.optimize import least_squares
H = 3.848
def fit(c, g, lab):
    i = np.argsort(g); c = c[i]; g = g[i]; s = np.sign(c[0]-c[-1]); L = abs(c[-1]-c[0]); lg = np.log(g); X = np.stack([np.ones(len(g)), np.cos(2*np.pi*lg/H), np.sin(2*np.pi*lg/H)], 1)
    def res(q):
        y = np.log(np.abs(s*(c[0]-c)+np.exp(q[0])))-q[1]*lg; return y-X@np.linalg.lstsq(X, y, rcond=None)[0]
    o = min((least_squares(res, [np.log(z*L), 1.1]) for z in (.001, .01, .05)), key=lambda o: o.cost); print(lab, 'points %d gap %.1e..%.1e end %.7g rate %.3f rms %.4f' % (len(g), g[0], g[-1], c[0]+s*np.exp(o.x[0]), o.x[1], np.std(o.fun)))
G = {x['i']: x['gap'] for x in map(json.loads, open('gap.jsonl')) if x['res'] == 'MID' and x['wid'] < 2e-7 and x['gap'] > 4e-4}; fit(np.array(list(G)), np.array(list(G.values())), 'physical')
for F in ('s2', 's3', 's4', 's5'):
    R = {}
    for res in ('LO', 'MID'): R |= {x['c']: abs(x['gap']) for x in map(json.loads, open(F+'.jsonl')) if x['w'] <= 1.1e-6 and x['w'] <= 15*x['wid'] and x['res'] == res and (res == 'MID' or abs(x['gap']) > 0)}
    fit(np.array(list(R)), np.array(list(R.values())), F)
