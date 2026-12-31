"""Second evaluation of the stored certificates: decode nodes from cover_N*.jsonl, evaluate (2.2) with the Fourier code of hom.py (not sph.cpp) at random parameters, path points, all phi samples;
(derivatives are taken of the band-limited N=|b|^2 and X, not of N/X: X can be small on part of the circle and N/X is then not resolved by the Fourier grid)
and a completeness check of the cover: random parameters of the region must lie in a verified cell of the path cover and of the cap cover."""
import json, base64, zlib, sys, numpy as np, os
os.environ['HN']='128'
from hom import *; from midell import Qell; from lib import info; from run import KAP, KMIN
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); D={t:[json.loads(l) for l in open(f'cover_{t}.jsonl')] for t in ('S1','S2','C1','C2','N1','N2') if os.path.exists(f'cover_{t}.jsonl')}
for t in ('N1','N2'):
    good=[d for d in D[t] if d['ok']]; mn=9; bad=0; tot=0
    for _ in range(4000):
        d=good[rng.integers(len(good))]; b=d['b']; x=rng.uniform(b[0],b[1]); k=rng.uniform(b[2],b[3]); 
        if t=='N2': x=max(x,1e-4)
        e,dl=(x,1.) if t=='N1' else (1/x,x); raw=np.frombuffer(zlib.decompress(base64.b64decode(d['path'])),np.float32).astype(float); nd=raw.reshape(2,-1,26); h=Hom(e,k); w=info(1,e,k,0)[4]
        sg=int(rng.integers(2)); n=nd[sg]; j=int(rng.integers(len(n))); l=rng.random(); y=n[j]*(1-l)+n[j+1]*l if j<len(n)-1 else np.r_[1,rng.random()*n[-1][1:]/n[-1][0]]
        W=(h.e*(Qell(h.C)@h.e)).sum(0)/w   # Ĥ=d H=h4 W^2+d^2 gamma
        gam=sum(y[2+2*q]*np.cos(2*(q+1)*ph)+y[3+2*q]*np.sin(2*(q+1)*ph) for q in range(12)); Yy=(y[1]*W**2+dl**2*gam)/dl; s=y[0]
        X=h.tr_(Yy,4); bb=s*h.bD+h.grad(Yy,4); ww=(bb**2).sum(0)/X; Nb=(bb**2).sum(0); g=(1+h.tr/2)*ww+(h.tr_(Nb,6)*X-Nb*h.tr_(X,4))/X**2-s*h.dD-h.lap(Yy,4)+4*h.u*s; v=X*g/(np.abs(X*ww)); tot+=1; sgn=1 if sg==0 else -1
        ok=(sgn*X).min()>0 and v.min()>0; bad+=not ok; mn=min(mn,v.min())
        if not ok:
            seg=n[j] if j<len(n)-1 else np.zeros(26); y1=n[j+1] if j<len(n)-1 else n[-1]/n[-1][0]; st=int(j==len(n)-1); lam=l if not st else y[1]/y1[1]
            from lib import fN; o=fN(int(t[1]),x,k,st,sgn,lam,seg,y1,12,ph); i=v.argmin(); print('  violation',t,b,'at',x,k,'segment',j,'lambda',lam,'phi',ph[i],'hom value',v[i],'sph value',o[i,1]/o[i,2],'max |b|^2 ratio',(bb**2).sum(0)[i]/(bb**2).sum(0).max(),'residual of H_D equation',np.abs(h.tr_(h.HD,4)+h.D+(h.C@h.e*h.B).sum(0)).max(),'min over sph',(o[:,1]/o[:,2]).min())
    print(t,'stored paths evaluated by hom.py: samples',tot,'violations',bad,'smallest value of (2.2)/(X w)',round(mn,4))
inn=lambda B,x,q:((B[:,0]<=x)&(x<=B[:,1])&(B[:,2]<=q)&(q<=B[:,3])).any()
B={t:np.array([d['b'] for d in v if d['ok']]) for t,v in D.items()}; miss={}
for _ in range(100000):
    ch=int(rng.integers(1,3)); x=rng.uniform(0,3) if ch==1 else rng.uniform(0,1/3); e=x if ch==1 else (1/x); k=rng.uniform(KMIN(e),1); kap=np.sqrt(1-k*k)
    for t,q in ([(f'S{ch}',kap)] if kap<=KAP(e) else [(f'N{ch}',k),(f'C{ch}',k)]):
        if t in B: miss[t]=miss.get(t,0)+(not inn(B[t],x,q))
print('random parameters not in a verified cell:',miss)
