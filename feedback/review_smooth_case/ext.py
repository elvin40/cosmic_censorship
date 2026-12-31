"""Exterior self-similar system in (rho,X), X=rho H: polynomial. Own derivation. Origin = past cone (unstable node), sink (1/q,-k/q) = regular outgoing cone,
rho=0 with X!=0 = marginally trapped sphere. Window of C, saddle points S-,S+ (H=+1,-1), and a search for an invariant conic/cubic at k^2=1/3."""
import numpy as np
from scipy.integrate import solve_ivp
def f(l,y,k):
    r,X=y;q=1-k*k; return [((1-(k+q*X)**2)*r-q*X*X*(1-q*r))/q-r*r, X/q-2*r*X-k*r/q]
def run(k,C,e=1e-7,L=200):
    q=1-k*k;kap=k*k/q; s1=-(1+k*k)*q/(k*k*(1-2*k*k)); H=(1-s1*e-C*e**kap)/k
    ev=lambda l,y,k:y[0]; ev.terminal=True; ev.direction=-1
    ev2=lambda l,y,k:np.hypot(y[0]-1/q,y[1]+k/q)-1e-7; ev2.terminal=True
    s=solve_ivp(f,[0,L],[e,e*H],args=(k,),events=[ev,ev2],rtol=1e-12,atol=1e-20,method='DOP853'); return s
def code(k,C):
    s=run(k,C); y=s.y[:,-1]
    return 0 if len(s.t_events[1]) else int(np.sign(y[1])) if len(s.t_events[0]) else 9
def edge(k,val,a,b):                # val on side a
    for _ in range(80):
        m=(a+b)/2; a,b=(m,b) if code(k,m)==val else (a,m)
    return b
if __name__=="__main__":
    for k2 in (.1,.3,.32,.33,1/3,.34,.36):
        k=k2**.5; q=1-k2; lo=edge(k,1,-1.,20.); hi=edge(k,-1,20.,-1.)
        S=[(1/(2*(1+k)),1/(2*(1+k))),(1/(2*(1-k)),-1/(2*(1-k)))]
        J=lambda y:np.array([[(f(0,np.array(y)+d,k)[i]-f(0,np.array(y)-d,k)[i])/2e-6 for d in np.eye(2)*1e-6] for i in (0,1)])
        near=[min(np.hypot(*(run(k,c).y-np.array(s)[:,None])) ) for c,s in zip((lo,hi),S)]
        print('k2 %.5f lo %.8f hi %.8f width %.2e  FRW-type C=0 outcome %d | saddles residual %.1e %.1e eig %s %s | closest approach of lo-orbit to S(H=1) %.1e, hi-orbit to S(H=-1) %.1e'%(k2,lo,hi,hi-lo,code(k,0.),max(map(abs,f(0,S[0],k))),max(map(abs,f(0,S[1],k))),np.round(np.linalg.eigvals(J(S[0])),4),np.round(np.linalg.eigvals(J(S[1])),4),*near),flush=True)
    k=3**-.5; lo=edge(k,1,-1.,20.); s=run(k,lo); S=np.array([[1/(2*(1+k))]*2]); i=np.arange(s.y.shape[1]); d=np.hypot(*(s.y-S.T)); j=np.argmin(d); Y=s.y[:,:j+1]; Y=Y[:,Y[0]>1e-3]
    print('separatrix at 1/3 up to S-: points',Y.shape[1],'closest',d[j])
    for deg in (2,3,4):
        M=np.array([[a**i*b**m for i in range(deg+1) for m in range(deg+1-i)] for a,b in Y.T]); M/=np.abs(M).max(0); u,sv,v=np.linalg.svd(M); print('deg',deg,'smallest singular values',sv[-3:],)
