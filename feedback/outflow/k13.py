"""K=1/3 and the one-parameter family of self-similar interiors: gain at insertion of the amplitude perturbation g_h=1+a-2 zeta dzeta_h/q_h against 1-K.
dzeta_h = zeta - int dB theta dx/x, dB=s d/ds B (amplitude derivative), q_h = s d/ds log(1+a). One outgoing cone only."""
import os,sys; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../zero_number']
import numpy as np; from scipy.integrate import cumulative_simpson as cs
from kern13 import selfsim
def one(l,th,s=1.):                       # returns a, zeta at amplitude s, from theta(log x); core x->0: theta~x
    x=np.exp(l); T=s*th; L=np.r_[0,cs(T*T,x=l)]+T[0]**2/2; g=np.exp(L); gb=(np.r_[0,cs(g*x,x=l)]+x[0]*(1+T[0]**2/6))/x; B=gb/gb[-1]; I=np.r_[0,cs(B*T,x=l)]; return g[-1]/gb[-1]-1,-(I[-1]+B[0]*T[0])
for K in (.2,.3,1/3,.36,.45,.5761319757,.6968848):
    x,th,a,B,sg=selfsim(K,8001); l=np.log(x); l=np.linspace(l[0],l[-1],len(x)); e=1e-4; A,Z=one(l,th); p=one(l,th,1+e); m=one(l,th,1-e); q=(np.log(1+p[0])-np.log(1+m[0]))/(2*e); dz=(p[1]-m[1])/(2*e); g=1+A-2*Z*dz/q
    print('K %.6f a_C %.6f zeta^2 %.6f theta_C %.5f q_h %.6f dzeta_h/zeta %.6f | loss %.6f against 2K %.6f | gain %.6f, excess over 1-K %+.6f'%(K,A,Z*Z,th[-1],q,dz/Z,2*Z*dz/q,2*K,g,g-1+K))
