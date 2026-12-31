# Hedgehog map R^{1+3}->S^3, with gravity (coupling al, equations of STABLE_NAKED.md 3.2, lam=1).
# w = 1/z: centre w=oo, past cone N w=1, t=0 w=0, future cone H w=-1. Smooth at H iff sin 2F(H)=0.
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
pi=np.pi
def Dq(G,w,al):                      # D = 1+al(w^2-1)G^2 D^2, branch D->1
    c=al*(w*w-1)*G*G
    return 2/(1+np.sqrt(1-4*c)) if 1-4*c>=0 else np.nan
def rhs(al):
    def f(w,y):                      # y=(F,M), M=A q F_w
        F,M=y; s=1-2*al*np.sin(F)**2
        # solve G from M = s/(2-D)*D*G
        G=M/s
        for _ in range(60):
            D=Dq(G,w,al); Gn=M*(2-D)/(s*D)
            if not abs(Gn-G)>1e-15*(1+abs(G)): break
            G=Gn
        return [G,np.sin(2*F)/(D*(w*w-1))]
    return f
def shoot(b,al,F0=pi/2,w1=-1+1e-9,e=1e-5,sgn=-1):
    s=1-2*al*np.sin(F0)**2; k=b*np.cos(2*F0)   # M'(1)=lim sin2F/(w^2-1)
    d=sgn*e; F=F0+b*d+(k/s)*d*d/2 if al==0 else F0+b*d; M=s*b+k*d
    return solve_ivp(rhs(al),[1+d,w1],[F,M],rtol=1e-11,atol=1e-13,method='DOP853',dense_output=True)
def side(b,al,W=300.):               # n=0: does F leave (0,pi/2) through 0 (+1) or turn back upward (-1) going to the centre
    r=shoot(b,al,w1=W,sgn=1); F=r.y[0]; G=r.y[1]
    i=np.argmax(F<=0) if (F<=0).any() else len(F); j=np.argmax(G>0) if (G>0).any() else len(F)
    return 1 if i<j else -1
if __name__=='__main__':
    print('alpha n  b=F_w(N)  F(t=0)/pi  F(H)/pi  sin2F(H)  min A on exterior')
    for al in (0.,0.01,0.03,0.05,0.065):
        lo,hi=-0.9,-1.6                          # side(lo)=-1, side(hi)=+1
        assert side(lo,al)==-1 and side(hi,al)==1
        for _ in range(48):
            m=(lo+hi)/2
            if side(m,al)<0: lo=m
            else: hi=m
        b=(lo+hi)/2; r=shoot(b,al); F0=r.sol(0.)[0]; FH=r.y[0,-1]
        A=min((1-2*al*np.sin(F)**2)/(2-Dq(rhs(al)(w,[F,M])[0],w,al)) for w,F,M in zip(r.t,*r.y))
        print(al,0,'%.8f %.8f %.8f %.3e %.4f'%(b,F0/pi,FH/pi,np.sin(2*FH),A),'end w',r.t[-1])
    print('exterior alone, F(N)=0, small amplitude e: F(H)/e^3, prediction from the cubic Wronskian condition')
    for e in (0.4,0.2,0.1,0.05):
        r=shoot(-2*e,0.,F0=0.); print(e,r.y[0,-1]/e**3)
    # F=eG+e^3 f3, G=1-w^2, f3''-2f3/(w^2-1)=-(4/3)G^3/(w^2-1)=(4/3)G^2; times G, integrate: 2 f3(-1)... 
    print('predicted |f3(H)| =',(4/3)*(32/35)/2)
