"""Best cone: Q(f)=l(f)^2-|f|^2/((1+c)|x0|^2), |.|=L2(0,1;dx) of dh, l=V_f(x1)/V_x0(x1), x0=h in the gauge dphi(1)=0.
Reports t-interval with P'QP-tQ>0, and the four numbers of the ball cone |f-l x0|<=d|x0| l: a=l(P x0), c=|Px0-a x0|, B=sup l(Pd), D=sup|Pd-l(Pd)x0| over l(d)=0, |d|=|x0|; invariance iff (sufficient) c+Dd<=d(a-Bd)."""
from quadratic import *
from multiprocessing import Pool
def ortho(o,n,G,Qp,M):
    Bs=np.polynomial.chebyshev.chebvander(2*o.x-1,n-1); C=Qp@Bs; y,wq=np.polynomial.legendre.leggauss(160); Ev=o.ev(np.eye(M),(y+1)/2)*np.sqrt(wq/2)[:,None]
    U,s,Vt=np.linalg.svd(Ev@C,full_matrices=False); return Ev,C@Vt[:-1].T/s[:-1]
def four(o,Ev,Z,P,l,x0):
    nr=np.linalg.norm(Ev@x0); lz=l@Z; Nn=np.linalg.svd(lz[None])[2][1:].T; Y=Z@Nn*nr; PY=P@Y; lP=l@PY; a=l@P@x0; c=np.linalg.norm(Ev@(P@x0-a*x0))/nr; B_=np.linalg.norm(lP); D_=np.linalg.norm(Ev@(PY-np.outer(x0,lP)),2)/nr
    ds=np.geomspace(.02,3,400); ok=[d for d in ds if c+D_*d<=d*(a-B_*d)]; return a,c,B_,D_,(ok[0],ok[-1]) if ok else None
def solve(o,P,Qp,l,x0,n,M,cs=(.05,.1,.16,.24,.35,.5,.8,1.2,2.)):
    Ev,Z=ortho(o,n,None,Qp,M); nr=np.linalg.norm(Ev@x0); PZ=P@Z; G0=Z.T@(Ev.T@(Ev@Z))/nr**2; G1=(Ev@PZ).T@(Ev@PZ)/nr**2; lz=l@Z; lp=l@PZ; best=(-np.inf,)
    for c in cs:
        q0=np.outer(lz,lz)-G0/(1+c); q1=np.outer(lp,lp)-G1/(1+c); nm=abs(np.linalg.eigvalsh(q0)).max(); m=[np.linalg.eigvalsh(q1-t*q0)[0]/(t*nm) for t in TS]
        if max(m)>best[0]: ok=[t for t,v in zip(TS,m) if v>0]; best=(max(m),c,TS[int(np.argmax(m))],(ok[0],ok[-1]) if ok else None)
    return best,four(o,Ev,Z,P,l,x0)
TS=np.geomspace(.01,12000,90)
def job(a):
    tag,T,M,n,x1s=a; B,S=bgrun(tag,128,Tend=7.5); K=kit(B,S,T,M); o,h=K['o'],K['h']; Qp,P=quot(K); x0=Qp@h; b=max(((x1,)+solve(o,P,Qp,ell(K,o,x1,x0),x0,n,M) for x1 in x1s),key=lambda q:q[1][0]); return a[:4],b
def show(b): 
    x1,(m,c,t,rg),(a,cc,B_,D_,ok)=b; return 'x1 %.2f margin %+.3f c %.2f t %.0f '%(x1,m,c,t)+('t-range %.0f..%.0f growth>=%.1f rate>=%.2f'%(*rg,np.sqrt(rg[1]),np.log(rg[1])/2/HE) if rg else 'NOT invariant')+' | a %.1f c %.2f B %.1f D %.1f ball radii %s'%(a,cc,B_,D_,None if ok is None else '%.2f..%.2f'%ok)
if __name__=='__main__':
    X=(.4,.45,.5,.6,.8,1.)
    J=[(TAGS[0],T,64,24,X) for T in np.arange(4.0,5.72,.1)]+[(TAGS[0],T,64,24,(.45,)) for T in np.arange(4.55,5.1,.05)]+[(TAGS[1],T,64,24,(.45,)) for T in np.arange(4.0,4.65,.05)]+[(TAGS[0],4.86,M,n,(.45,)) for M,n in ((48,16),(64,24),(64,32),(96,48),(128,64))]+[(TAGS[1],4.36,M,n,(.45,)) for M,n in ((64,24),(96,48))]+[(TAGS[0],4.86+HE,64,24,(.45,)),(TAGS[0],4.86,64,24,(.3,)),(TAGS[0],4.86,64,24,(.4,)),(TAGS[0],4.86,64,24,(.5,)),(TAGS[0],4.86,64,24,(1.,))]
    with Pool(12) as p:
        for q,b in p.imap(job,J): print(q[0][4:],'T %.2f M %d n %d'%q[1:],show(b),flush=True)
    print('CONTROLS: self-similar backgrounds, no reflection (sign +1), axis h+const')
    from css576 import guess,newton
    for k2 in (1/3,.57613):
        o=Ops(48); h,_,_=newton(o,guess(k2,o)); k,a,Kg=lin(o,h,np.eye(48),(1,1,1)); P=sl.expm(Kg/(-a)*HE); W,R,pu,pux,g,gb=wmaps(o,h); K=dict(W=W,pu=pu,pux=pux,P=P,o=o); Qp,P=quot(K); w=np.linalg.eigvals(P); print('k2 %.4f leading multipliers of the quotient'%k2,np.round(np.sort(abs(w))[::-1][:4],3))
        for cst in (0,.5,1.,2.,4.,-1.,1e3):
            for sg in (1,-1):
                x0=Qp@(h-h[0]+cst); bb=max(((x1,)+solve(o,sg*P,Qp,ell(K,o,x1,x0),x0,20,48) for x1 in X),key=lambda q:q[1][0]); 
                if sg==1 or bb[1][0]>0: print('  const %g sign %d'%(cst,sg),show(bb),flush=True)
