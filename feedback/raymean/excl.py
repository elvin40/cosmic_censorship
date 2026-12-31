"""Re-evaluate every excluded optimizer record with the corrected solver (runs with K>12 are not regular), uniform and clustered grids."""
import adv,json,sys;from core import *;import adv3m as m
def cl(N,e=5e-3): t=np.linspace(0,1,N);a=np.arcsinh(1/e);v=.4*t+.6*(1-e*np.sinh(a*(1-t)));v[0]=0;v[-1]=1;return v
for d in map(json.loads,open('excluded.jsonl')):
    o=[];old=d['fine'][1]
    for G in (lambda N:np.linspace(0,1,N),cl):
        for N in (641,1281):
            w=G(N);g=adv.basis(d['b'],w)@np.array(d['c']);g-=g[0];g/=np.ptp(g);s=thr(w,g,26);n,R,pk=run(w,d['x']*s*g);q=slice(N//8,None);ok=R[0][q]>1e-6;a=margin(R)[q][ok];b=m.m2(R)[q][ok];i=a.argmin();o.append((round(float(a.min()),4),round(float(b.min()),4),float('%.3g'%R[0][q][ok][i]),float('%.3g'%R[0].max())))
    print(d['file'],d['b'],d['x'],d['r'],'old 1281: margin %.3g K %.3g Kmax/last %.3g'%(old[0],old[2],old[5]),'| new (G) margin, comb. margin, K at min, max K; uniform 641,1281, clustered 641,1281:',o,flush=True)
