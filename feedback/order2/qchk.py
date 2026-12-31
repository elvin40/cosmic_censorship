"""Second-order formula (4.4): [W/flat - J/flat]/s^2 against Q_p(h), source (0,p), target 1."""
from adv import *
R=np.random.default_rng(3)
for p in (.25,.5,.9):
    for nm,f in (('v',lambda v:v),('sin7v',lambda v:np.sin(7*v)),('v-v^3',lambda v:v-v**3)):
        xs=np.linspace(0,1,81);A,_=form(p,0,4,xs);Q=f(xs)@A@f(xs);o=[]
        for N in (101,201,401):
            v=np.linspace(0,1,N);s=.02;j=int(round(p*(N-1)));h=s*f(v);w=resp1(v,h,[j])[2][0]
            r=v;ph=np.r_[h[0],np.cumsum((h[1:]+h[:-1])/2*v[1])/v[1:]];q=np.r_[0,(h-ph)[1:]**2/v[1:]];L=np.r_[0,np.cumsum((q[1:]+q[:-1])/2*v[1])];g=np.exp(L);gb=np.r_[1,np.cumsum((g[1:]+g[:-1])/2*v[1])/v[1:]]
            J=gb[j]*g[-1]/gb[-1];o.append((w-J)/s**2)
        print(p,nm,'code',np.round(o,5),'Q_p',round(Q,5))
