"""Cases with kappa/(2(e^K-1))<1 in order.jsonl, repeated on grids clustered at the critical ray. viol.log"""
import json
from data import *
R=[json.loads(l) for l in open('order.jsonl')];V=[r for r in R if r.get('E',9)<1-1e-6 or r.get('m',9)<2-1e-6];print(len(V),'cases below 1:',[(r['key'],round(r['E'],3),'%.3g'%r['KE'],r['vE']) for r in V])
for k,e in dict.fromkeys((r['line'],r['eps']) for r in V):
    R0=L[k][0] or refcma.vgrid(L[k][2],3)[-1];c=[r['vE'] for r in V if r['line']==k][0]
    for N in (401,801,1601):
        v=dn.grid(R0,N,c,1e-2*e**.5,.7);h=L[k][1](np.minimum(v+1e-300,R0));h=h*thr(v,h,1e-14)*(1-e);C,K,kap,A,_=d(v,h,h);J=np.arange(N//12,N);j=J[np.argmin(A[24,J])];print(k,e,N,'code',C,'min kappa/K %.5f, min kappa/(2(e^K-1)) %.5f at v %.4f, K at last ray %.4g'%(A[23,J].min(),A[24,j],v[j],K[-1]),flush=True)
