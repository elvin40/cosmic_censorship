"""Shell inequality (8.1), b=1: amplitude A on a cap (fraction 1/n of the sphere), o outside. Threshold A_c(o). Second differences decide: A_c convex in o <=> trapped side convex in (o,A); concave <=> untrapped side convex. Same for (o^2,A^2)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def out(eps,o):   # from the antipode, w(0)=0, Lap w=1-o^2/2 e^{-w}
    c=1-o*o/2;s=solve_ivp(lambda t,y:[y[1],1-o*o/2*np.exp(-y[0])-y[1]/np.tan(t)],(1e-6,np.pi-eps),[0,c*5e-7],rtol=1e-11,atol=1e-13);return s.y[:,-1]
def bd(eps,lam):
    s=solve_ivp(lambda t,y:[y[1],1-lam*np.exp(-y[0])-y[1]/np.tan(t)],(1e-6,eps),[0,(1-lam)*5e-7],rtol=1e-11,atol=1e-13);return s.y[:,-1]
def Ac(n,o):
    eps=np.arccos(1-2/n);w,p=out(eps,o)
    if p<1e-9: return 2**.5
    f=lambda l:bd(eps,l)[1]+p
    hi=1.01
    while f(hi)>0: hi*=1.2
    l=brentq(f,1,hi,xtol=1e-13);w0=w-bd(eps,l)[0];return (2*l*np.exp(w0))**.5
for n in (1.2,2,4,7,20,100):
    o=np.linspace(0,2**.5*.999,21);A=np.array([Ac(n,x) for x in o]);d=np.diff(A,2);M=np.linspace(0,1.996,21);B=np.array([Ac(n,x**.5)**2 for x in M]);e=np.diff(B,2)
    print('n',n,'A_c(0) %.4f'%A[0],'A_c second diff min %.2e max %.2e'%(d.min(),d.max()),'| in squares min %.2e max %.2e'%(e.min(),e.max()),flush=True)
