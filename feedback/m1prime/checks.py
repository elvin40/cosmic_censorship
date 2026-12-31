"""Checks for M1PRIME.md: (1) focal-point criterion on incoming cones, (2) scaling weights, (3) v-measure accounting."""
import numpy as np
from fractions import Fraction as Fr
rng=np.random.default_rng(1)
# (1) a''=-V a, a(0)=v, a'(0)=-1, first zero ell. Claims: 4B >= 1-ell/v, F=int a^2 V >= v^2/(4 ell)-v/2
def run(V,h,v):   # V piecewise constant on steps h: exact step
    a,p,F,I,x=v,-1.,0.,0.,0.; Is=[]
    for q in V:
        w=np.sqrt(q)
        if w*h<1e-9: an,pn=a+p*h,p
        else: an,pn=a*np.cos(w*h)+p*np.sin(w*h)/w,-a*w*np.sin(w*h)+p*np.cos(w*h)
        if an<=0: 
            lo,hi=0,h
            for _ in range(60):
                m=(lo+hi)/2
                f=a+p*m if w*h<1e-9 else a*np.cos(w*m)+p*np.sin(w*m)/w
                lo,hi=(m,hi) if f>0 else (lo,m)
            ell=x+lo; I2=I+q*lo; Is.append((x+lo,I2)); F+=q*lo*a*a/3
            # maximum of (ell-y) int_0^y V inside each cell, on a fine subgrid
            ys=np.linspace(0,ell,20*len(Is)+1); xs=np.array([0]+[s[0] for s in Is]); II=np.array([0]+[s[1] for s in Is])
            return ell,np.max((ell-ys)*np.interp(ys,xs,II)),F
        F+=q*h*(a*a+a*an+an*an)/3   # chord <= concave a: underestimates F
        I+=q*h; x+=h; a,p=an,pn; Is.append((x,I))
    return None
wB=9;wF=9;n=0
for t in range(3000):
    v=10**rng.uniform(1.5,4); N=300; h=1/N
    V=np.zeros(N)
    for _ in range(rng.integers(1,6)):
        i=rng.integers(0,N); j=min(N,i+rng.integers(1,N)); V[i:j]+=10**rng.uniform(-1,3)
    r=run(V,h,v)
    if r is None: continue
    ell,B,F=r; n+=1; wB=min(wB,4*B/(1-ell/v)); wF=min(wF,F/(v*v/(4*ell)-v/2))
print('focal cases',n,'min 4B/(1-l/v)',round(wB,3),'min F/bound',round(wF,3)); assert n>500 and wB>=1 and wF>=1
# sharpness of 1/4: V=c/(1-x)^2 up to 1-eps, c slightly above 1/4, then zero -> compare B
for c,T in ((.45,8),(.32,16),(.27,40)):
    tau=np.linspace(0,T,200001); d=tau[1]; w2=c-.25  # y=(1-x)^{1/2} g, g''=-(c-1/4)g, 1-x=e^{-tau}
    w=np.sqrt(w2); # a'(0)=0 gives g'(0)=g(0)/2 ; g=cos(w t)+sin(w t)/(2w); zero at t0
    t0=(np.pi-np.arctan(2*w))/w
    print('c',c,'zero after log-length',round(t0,2),'B <= c')
# (2) boost weights: unscaled decay r^-p, boost weight b (Psi_n: 2-n), v=v_j r', lam~v^1/2, s=v/lam
for name,p,b,k in (('beta',4,1,2),('rho',3,0,2),('betabar',2,-1,2),('alphabar',1,-2,2),('chihat',2,1,1),('chibarhat',1,-1,1),('eta',2,0,1)):
    e=Fr(k,1)*Fr(1,2)+Fr(b,2)-p     # s^k lam^b v^-p, s=v^{1/2}
    print(name,'scaled size on C_u1 ~ v^',e); assert e<0
# (3) accounting: short-lived cover finite measure, persistent cover need not
j=np.arange(1,60); g=2.**(j/2); m=2.**(-j)*1.0
print('persistent: sum gamma m',(g*m).sum().round(3),' sum gamma^2 (v-extent/4d)',(g**2).sum(),' short-lived v-extent/K',(g*m).sum().round(3))
