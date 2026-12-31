"""reads out/box_*.json, checks that the certified sub-intervals cover [0.4375,1] without gaps (exact dyadic comparison), prints the table"""
import json,glob
from fractions import Fraction as F
R=sorted((json.load(open(f)) for f in glob.glob('out/box_*.json')),key=lambda r:r['s'][0]); at=F(7,16); codes=set()
for r in R:
    codes.add(r['code'])
    for w in r['sub']:
        if not w['ok']: print(r['s'],w); continue
        assert F(w['s'][0])<=at,'gap before %s'%w['s'][0]; at=max(at,F(w['s'][1]))
    W=[w for w in r['sub'] if w['ok']]
    if W: print('%.5f-%.5f l0 %.1f N %d | residual %.1e | errors h %.1e logQ %.1e K %.1e | q max %.3f margin %.4f | R_C <= %.4f | <a> <= %.4f (approx value of mean a at l0 %.3f) | cpu-wall %.0f s'%(*r['s'],r['L0'],r['par'][0],max(r['maxres']),*[max(w['errors'][k] for w in W) for k in 'hqK'],max(w['q'][1] for w in W),min(w['margin'] for w in W),max(w['RC'] for w in W),max(w['meana'] for w in W),max(w['a0mean'] for w in W),r['time']))
print('covered from 0.4375 to',float(at),'sM at 0.4375 <=',R[0]['M0']*.4375,'M0',R[0]['M0'],'Dphi',R[0]['Dphi'],'code',codes)
