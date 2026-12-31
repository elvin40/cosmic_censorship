"""Explicit closed timelike curves: x=cos th, y=-q sin th, r=r0+r1 cos2th+r2 sin2th, sigma=s1 cos2th+s2 sin2th+s3 cos4th+s4 sin4th.
Search, rationalise, then interval check of g(T,T)<0 and dr+W<0 on [0,pi] (the curve is symmetric under th->th+pi)."""
import numpy as np, sys, json
from scipy.optimize import minimize
from fractions import Fraction as Fr
from mpmath import iv
def ev(p,th,ep,cc,m=np):
    q,r0,r1,r2,s1,s2,s3,s4=p; C,S_=m.cos(th),m.sin(th); C2,S2,C4,S4=m.cos(2*th),m.sin(2*th),m.cos(4*th),m.sin(4*th)
    x,y,xd,yd=C,-q*S_,-S_,-q*C; r=r0+r1*C2+r2*S2; rd=2*(r2*C2-r1*S2); sd=2*(s2*C2-s1*S2)+4*(s4*C4-s3*S4)
    l1,l2=ep+cc,ep-cc; S=l1*x*x+l2*y*y; D=r*r+S*S; F=r+ep*S; w=rd-2*l2*y*xd+2*l1*x*yd; b=sd-4*(l1*x*x*x/3+l2*x*y*y)*yd
    return D*(D*(xd*xd+yd*yd)+b*w)+F*b*b, w, D, r, F
def find(ep,cc):
    th=np.linspace(0,np.pi,181); rng=np.random.default_rng(1); best=(9,None)
    def cost(p):
        Q,w,D,r,F=ev(p,th,ep,cc); return max(np.max(Q/D**1.5/(1+abs(w))),np.max(w)/3)
    for j in range(60):
        q=rng.uniform(.5,1.8); p=np.r_[q,rng.uniform(-6,3),rng.normal(size=6)*2]
        for _ in range(3): p=minimize(cost,p,method='Nelder-Mead',options=dict(maxfev=3000,adaptive=True)).x
        if cost(p)<best[0]: best=(cost(p),p)
        if best[0]<-.05: break
    return best
def certify(p,ep,cc):
    P=[Fr(float(v)).limit_denominator(1000) for v in p]; I=lambda f:iv.mpf(f.numerator)/f.denominator
    Pi=[I(v) for v in P]; e,c=I(Fr(str(ep))),I(Fr(str(cc))); stack=[(Fr(0),Fr(22,7))]; n=0
    while stack:
        a,b=stack.pop(); th=iv.mpf([I(a).a,I(b).b]); Q,w,*_=ev(Pi,th,e,c,iv); n+=1
        if Q.b<0 and w.b<0: continue
        if b-a<Fr(1,20000): return False,n,P
        m=(a+b)/2; stack+=[(a,m),(m,b)]
    return True,n,P
if __name__=='__main__':
    out=[]
    for ep,cc in [(5,3),(5,1),(2,1),(2,.5),(1,.8),(.3,.29),(3,2),(2,1.9)]:
        f,p=find(ep,cc); ok,n,P=certify(p,ep,cc) if f<0 else (False,0,[]); th=np.linspace(0,np.pi,400); Q,w,D,r,F=ev(p,th,ep,cc)
        print(ep,cc,'max',round(f,4),'interval-certified',ok,n,'r in',r.min().round(3),r.max().round(3),'F min',F.min().round(3),[str(v) for v in P],flush=True)
        out.append(dict(eps=ep,c=cc,cert=ok,p=[str(v) for v in P])); json.dump(out,open('ctc_loop.json','w'))
