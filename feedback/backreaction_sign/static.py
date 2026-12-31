"""Theorem S: #(Re rate>1)=n_-(F_eps) for time-independent operators; own operators of dg.py. Static K=1/3, K=0.576; averages of solutions 1,2,3."""
import sys; sys.argv=['x']; from dg import *; from scipy.linalg import eigh; import lib
from scipy.optimize import brentq
def rep(nm,s,L0,L1,B,cov,es):
    W=s.w[:,None]; F0=2*s.T.T@((s.w*(B-s.x))[:,None]*s.T)+2*s.F.T@((s.w*s.xi)[:,None]*s.F); G=s.T.T@(W*s.T)+np.outer(s.y,s.y); r=[]
    for e in es:
        ev=np.linalg.eigvals(L0+e*L1).real; r.append('%.3f: %d/%d (%.3f)'%(e,(ev>1).sum(),(eigh(F0-e*cov,G)[0]<-1e-10).sum(),ev.max()))
    pos=eigh(F0,G)[0][0]>0; print(nm,'min(B-x) %.4f F0>0 %s'%((B-s.x).min(),pos),'eps_c=1/max Var/F0 = %s'%('%.5f'%(1/eigh(cov,F0)[0][-1]) if pos else 'n/a'),'| eps: #rates>1 / n_-(F_eps) (max rate) |',', '.join(r),flush=True)
def cov(s): C=s.fld['Gam']; return C.T@((s.w*s.fld['G'])[:,None]*C)
es=(0,.25,.5,.75,.8,.9,1.,1.5,2.,2.1,2.2,3.)
s=DG(8,14,.05); sg=np.array([brentq(lambda z:z*np.sqrt(2-z)-x,0,1) for x in s.x]); th=np.sqrt(3)*sg/(4-3*sg); P,R=s.ops(th+s.I@(th*s.xi)); rep('K=1/3 closed form',s,P,R,s.fld['B'],cov(s),es)
d=lib.F; sys.path[:0]=[d+'/return_map',d+'/ladder']; import family as fm, full; o=full.S(9,8,12,.05,X1=1.); o.del_=1-o.x; o.del_[-1]=0; o.del_[0]=1; h,_=fm.state(.5761341,o); P,R=s.ops(o.ev(s.x)@h); rep('K=0.576 (stored solver)',s,P,R,s.fld['B'],cov(s),es)
for nm,a in (('s1el',(8,10,.06)),('s2a',(14,12,.03)),('s3a',(14,12,.03))):
    try: dd=lib.load(nm,200,(13,9) if nm=='s1el' else ())
    except Exception as x: print(nm,'load failed',repr(x)[:100]); continue
    s=DG(*a); qo=dd['s']; ev=(qo.ev if hasattr(qo,'ev') else qo.o.ev)(s.x).T; hs=dd['hs']@ev; X=[0,0,0,0]; m=100
    for i in range(m): P,R=s.ops(hs[2*i]); X=[u+v/m for u,v in zip(X,(P,R,s.fld['B'],cov(s)))]
    rep(nm+' averaged',s,*X,(0,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,1.))
