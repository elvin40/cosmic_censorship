# check of the symplectic law  w' = 3 w - (y1 y2' - y2 y1'),  w = int_0^1 (f1 f2_y - f2 f1_y) dy, f = y^{3/2} dB, y_i = dB_i(C),
# and of  d2[-log A_C] = <d2 K> - <d2 log rho>_G - Var_G(dK - dlog rho)  (weight G = 2 x rho e^{-K} / normalization)
import numpy as np, crit5 as c
from scipy.interpolate import CubicSpline as CS
def run(pert,N,L=2.0,rout=2.2,eps=1e-4):
    old=c.data
    def data(p,N,rout):
        r=np.linspace(0,rout,N+1)[1:]; B=p*r**2*np.exp(-r**2); dB=p*(2*r-2*r**3)*np.exp(-r**2)
        for e,(k,m) in zip(pert,((2,1.5),(4,2.5))): B=B+eps*e*r**k*np.exp(-m*r**2); dB=dB+eps*e*(k*r**(k-1)-2*m*r**(k+1))*np.exp(-m*r**2)
        return r,r*dB+1.5*B
    c.data=data; S=[]
    c.evolve(1.0,N,rout,lambda u,r,h,B,th,g,H,lab:S.append((float(CS(lab,r)(L)) if lab[-1]>L>lab[0] else 0.,r.copy(),h.copy(),B.copy())))
    c.data=old; return [s for s in S if s[0]>0.5]
Y=np.linspace(0,1,801)
def prof(S,t):
    T=-np.log([s[0] for s in S]); i=np.searchsorted(T,t)-2; out=[]
    for k in range(4):
        rc,r,h,B=S[i+k]; out.append(Y**1.5*CS(np.r_[0,r],np.r_[0,B])(Y*rc))
    return CS(T[i:i+4],np.array(out))(t)
for N in(400,800):
    R=[run(e,N) for e in((0,0),(1,0),(0,1))]; t0=max(-np.log(S[0][0]) for S in R)
    ts=t0+.1+np.arange(13)*.05; W=[];y=[]
    for t in ts:
        b=prof(R[0],t); f1,f2=((prof(S,t)-b)/1e-4 for S in R[1:]); W.append(np.sum(f1[:-1]*f2[1:]-f2[:-1]*f1[1:])); y.append((f1[-1],f2[-1]))
    W=np.array(W); y=np.array(y); w=CS(ts,W); y1,y2=CS(ts,y[:,0]),CS(ts,y[:,1])
    for k in(3,6,9): t=ts[k]; lhs=w(t,1); fl=y1(t)*y2(t,1)-y2(t)*y1(t,1); print(N,'t=%.2f w=%.5f w\'=%.5f  3w-flux=%.5f  2w-flux=%.5f  flux=%.5f'%(t,w(t),lhs,3*w(t)-fl,2*w(t)-fl,fl))
# variance identity, arbitrary profile
x=np.linspace(0,1,20001)[1:]; B0=.3*x**2*np.cos(2*x); q=x**2*(1-.7*x)
def AC(s,parts=False):
    B=B0+s*q; th=x*np.gradient(B,x); f=2*th**2/x; I=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(x))]); K=I[-1]-I; w=2*x*c.rho(B)*np.exp(-K)
    return (w,K,np.log(c.rho(B))) if parts else np.trapezoid(w,x)
e=1e-2; num=(-np.log(AC(e))+2*np.log(AC(0))-np.log(AC(-e)))/e**2
w,K0,L0=AC(0,1); _,Kp,Lp=AC(e,1); _,Km,Lm=AC(-e,1); G=w/np.trapezoid(w,x); m=lambda z:np.trapezoid(G*z,x)
d1=(Kp-Km-Lp+Lm)/2/e; print('variance identity: numeric',num,' formula',m((Kp-2*K0+Km)/e**2)-m((Lp-2*L0+Lm)/e**2)-(m(d1**2)-m(d1)**2))
