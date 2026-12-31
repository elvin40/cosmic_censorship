"""stage-1 look: tuned trajectories on the two sides of the jump at given i"""
from gapb import *; from state import *
i = float(sys.argv[1]); r = [x for x in map(json.loads, open('gap.jsonl')) if x['i'] == i and x['wid'] < 1e-9][-1]; P = {p[0]: p[1:] for p in r['path']}; K = sorted(P); k = int(np.argmax([abs(P[b][1]-P[a][1]) for a, b in zip(K, K[1:])]))
for j in K[k:k+2]:
    f = lambda A, us=(): run(data(cc(i, j), A), R0, usnap=us, **MID); lo, hi, ol, oh = thr2(f, P[j][0], 3e-14, 0.); us = oh[1]
    E = extrema(oh[3][:, 0], oh[3][:, 1]); print('j', j, 'A', repr(lo), repr(hi), 'us', us, 'maxmu', ol[3][:, 2].max()); print(' u', E[:, 0].round(6)); print(' phi', E[:, 1].round(3))
    for ue in map(float, sys.argv[2:]): print('  T for u*=%g' % ue, (-np.log(np.abs(ue-E[:, 0]))).round(3))
