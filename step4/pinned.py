"""Polar l >= 2 modes for backgrounds that are NOT smooth at the past cone (Christodoulou family, K = k^2 < 1/3).
Same equations as modes.py. New unknown eta: the angular displacement of the cone, r_c -> r_c + eta Y (-u)^(1-lam).
p = phat - eta tau (x/xc)^l, so phat has no term s^kappa forced by the shifted background (s = distance to the cone).
Derivatives of the background come from the ODE, not from the interpolant."""
from modes import *
def pinned(K,l,N):
    k=np.sqrt(K); s,xc=background(K); n=N; L=l*(l+1)
    y=np.cos(np.pi*(np.arange(N)+.5)/N); x=xc*(y+1)/2
    inv=np.linalg.inv(C.chebvander(y,N-1)); D=C.chebval(y,C.chebder(np.eye(N))).T@inv*2/xc
    end=C.chebvander(np.array([1.]),N-1)@inv
    tq,wq=Lg.leggauss(N+20); tq=(tq+1)/2; wq=wq/2
    I=lambda m:sum(w*t**(m-1)*C.chebvander(2*x*t/xc-1,N-1) for t,w in zip(tq,wq))@inv
    Y=np.array([s.sol(brentq(lambda a:s.sol(a)[0]-xi,0,60,xtol=1e-14)) for xi in x]).T
    _,th,g,gb=Y; d_=gb/2-x
    g1=g*th**2/x; gb1=(g-gb)/x; dd=gb1/2-1
    M=k-(g-gb)*th/(2*x); H1=M/d_; t1=H1-th/x
    M1=-((g1-gb1)*th+(g-gb)*t1)/(2*x)+(g-gb)*th/(2*x**2); H2=(M1-H1*dd)/d_; t2=H2-t1/x+th/x**2
    T=th/x; T1=(t1-T)/x; T2=(t2-2*T1)/x         # tau and derivatives
    d=np.diag; Id=np.eye(n); E=lambda a:a*Id+d(x)@D
    Z=np.zeros((n,n)); z=np.zeros((n,1)); P=np.hstack([Id,Z,z]); Q=np.hstack([Z,Id,z])
    et=np.zeros((1,2*n+1)); et[0,-1]=1; c=lambda v:v[:,None]@et
    a=-1/xc**l
    Pf=P+a*c(T)                                    # P
    P1=D@P+a*c(T1); P2=D@D@P+a*c(T2); EP=l*Pf+d(x)@P1
    B=I(l+1)@d(T)@E(l)@P+a*c(T**2/2+(l-1)/2*(I(l+1)@T**2))
    EQ=E(l)@Q
    IR=I(l+2)@(2*d(x*T)@E(l)@P-4*d(x)@B-(1-L/2)*EQ+4*d(x*T)@Pf) \
       +a*c(2*l*(I(l+2)@(x*T**2))+x*T**2-(l+3)*(I(l+2)@(x*T**2)))
    W=d(g)@IR; U=I(l-1)@W                          # (l-1+xD)U = W
    F=d((2+L)*g*x)@B+L*(L-2)/4*d(g)@Q-L/2*(4*U+W); Nn=I(l+1)@F   # (l+1+xD)N = F
    ga=(gb-1)/x; ga1=(gb1-ga)/x; Ga=(g-1)/x
    xdEP=d(x)@((l+1)*P1+d(x)@P2)                   # xD of EP
    KP=(l+1)*Pf+d(x)@P1; xdKP=d(x)@((l+2)*P1+d(x)@P2)
    p=(2*l+2)*P1+d(x)@P2+d((l+2)*ga+x*ga1)@EP+d(ga)@xdEP-L*d(Ga)@Pf \
      +d(T)@(F+Nn)+d(x*T1)@Nn+L*d(T)@U
    q=d(1/x)@(.5*(d(gb)@E(l+1)@EQ+d(x*gb1)@EQ)+2*d(g*x)@B-2*U-W)
    leta=(1-K)*et-end@Nn*xc**l/2
    KT=((l+1)*T+x*T1)[:,None]
    Ki=np.linalg.inv(E(l+1))
    A=np.vstack([Ki@(p/2-l*KP-xdKP-a*KT@leta),Ki@(q-E(l)@E(l+1)@Q),leta])
    return sl.eigvals(A)
if __name__=='__main__':
    for K in (1/3,.5761319757,.6968790018,.01,.03,.05,.1,.15,.2,.25,.3):
        for l in (2,3,4):
            for N in (16,24,32,48,64): print(f'K={K:.4f} l={l} N={N} {top(pinned(K,l,N),6)}',flush=True)
