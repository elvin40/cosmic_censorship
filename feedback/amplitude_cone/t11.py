"""(a) Rank-1 (amplitude) against rank-2 cones (amplitude plus S=Lh, or plus x^j) at every instant, n=1..7, backgrounds from the ODE (residual <1e-9). (b) Is <h,S>_w>0 for all h? random profiles."""
from ac import *; from t5 import bode,ZK
from scipy.optimize import minimize_scalar
CG=np.arange(.2,.96,.05)
def rk(o,h,w,extra,deg):
    T,M,S,f=ops(o,h); L=T+M; N=gram(o,w); v=hu_(o,h); Z,K=basis(o,N,[v],deg); g=lambda y:Z.T@N@y; LL=np.array(Z.T@N@L@Z); E=[g(h)]+[g(e) for e in extra(S,o,L,h)]; U=np.linalg.qr(np.array(E).T)[0]; P=U@U.T; b=(-9,)
    for c in CG:
        Q=P-c*c*np.eye(len(P)); A=Q@LL; A=A+A.T; r=minimize_scalar(lambda s:-np.linalg.eigvalsh(A-2*s*Q)[0],bounds=(-3,6),method='bounded'); b=max(b,(-r.fun,c,r.x))
    return b
if __name__=='__main__':
    ex={'amplitude':lambda S,o,L,h:[],'amplitude+S':lambda S,o,L,h:[S],'amplitude+x':lambda S,o,L,h:[o.x],'amplitude+x^3':lambda S,o,L,h:[o.x**3]}
    for n in range(8):
        for M,deg in ((64,20),(96,32)):
            o=Ops(M); h,_=bode(ZK[n],o); print('n %d M %d'%(n,M),' | '.join('%s %s'%(wn,', '.join('%s %+.3f (c %.2f s %.2f)'%(k,*rk(o,h,w,e,deg)) for k,e in ex.items())) for wn,w in (('x(1-x)',YQ*(1-YQ)),('x^2(1-x)',YQ**2*(1-YQ)))),flush=True)
    rng=np.random.default_rng(0); o=Ops(48); 
    for wn,w in (('x(1-x)',YQ*(1-YQ)),('1-x',1-YQ),('x^2(1-x)',YQ**2*(1-YQ))):
        N=gram(o,w); r=[]
        for i in range(3000):
            c=rng.normal(size=6)/np.arange(1,7)**rng.uniform(0,2); h=np.polynomial.chebyshev.chebvander(2*o.x-1,6)[:,1:]@c; h=h/abs(h).max()*rng.uniform(.2,2.5); S=ops(o,h)[2]; r.append(h@N@S/(h@N@h))
        r=np.array(r); print('weight',wn,'fraction <h,S> <=0: %.4f, min %.3f max %.3f'%((r<=0).mean(),r.min(),r.max()))
