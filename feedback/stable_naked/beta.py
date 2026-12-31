"""Path with fixed deficit be=2*al*lam (=1-A at C), lam decreasing: al=be/(2lam) grows. Prediction: existence for lam>(1-be)/8. beta.py BE"""
from hom import *
be=float(sys.argv[1]); d=np.load('pts/0_0.3.npz'); G=Grid(int(d['ne']),12); v=d['v']; lam=float(d['lam']); a,a1=.3,be/2/lam   # start: end state of cont.py 0.3, then al up at fixed lam
q=.03
while a<a1:
    n=min(a*(1+q),a1)
    try: G2=Grid(max(8,int(np.ceil(v[-1]/1.6))),12); w=newton(G2,regrid(G,v,G2),n,lam); G,v,a=G2,w,n; q=min(q*1.3,.1)
    except (RuntimeError,np.linalg.LinAlgError):
        q/=2
        if q<1e-4: raise
out=open('beta_%g.jsonl'%be,'a'); ds=.05; ls=(1-be)/8; k=0
# parameter p=1/sqrt(lam/ls-1), roughly proportional to X
p=1/np.sqrt(lam/ls-1); dp=.1; vo=None
while p<20 and v[-1]<75:
    try:
        q=p+dp; l=ls*(1+1/q**2); ne=max(8,int(np.ceil(v[-1]/1.6))+1)
        G2=Grid(ne,12); w=regrid(G,v,G2); w=newton(G2,w,be/2/l,l); G,v,p,lam=G2,w,q,l; dp=min(dp*1.3,.25)
    except (RuntimeError,np.linalg.LinAlgError):
        dp/=2
        if dp<1e-3: print('fail',lam); break
        continue
    k+=1; b=v[2*G.N-1]; al=be/2/lam; e=exterior(b,al,lam); Ms=pmats(G,v,al,lam); w_,j=winding(Ms,(-.05,8.,30.),120); rr=realroots(Ms,-1.2,8.,80); o=dict(be=be,al=al,lam=lam,lamstar=ls,X=float(v[-1]),b=float(b),ext=e[0],xend=e[1],Aext=e[2],wind=float(w_),jump=float(j),N=round(w_)-1,rates=[float(x) for x in rr],ne=G.ne); out.write(json.dumps(o)+'\n'); out.flush()
    if k%3==0: print('lam %.6f (lam* %.6f) al %.4f X %.1f b*sqrt(al) %.5f %s N %d wind %.4f rates %s'%(lam,ls,al,v[-1],b*al**.5,e[0],o['N'],w_,np.round(rr,4)),flush=True)
