"""Test of SZ (5.44) for the full linearized system. Outgoing data at the cone with ZERO first-order terms, sigma away from -1.
The slope must come out of the ODE. Run: PYTHONDONTWRITEBYTECODE=1 feedback/sz_conflict/.venv/bin/python lean/SinghZheng/slope_check.py"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../feedback/sz_conflict'))
import numpy as np
from wronskian import BG, linmat, bg_rhs
from scipy.integrate import solve_ivp
def first(b,sig,t):
    k,K,q,t0,g=b.k,b.k2,b.q,b.t0,sig
    a0,A0=0.,1+sig/q
    m0=(-K*a0*(2+K+g)/2-k*(1+g)*A0)/((1+K)*(g-K))
    y=np.array([a0,0,A0,0,m0])
    def f(l,Y):
        M0,M1=linmat(k,*Y[:4]); return np.concatenate([[*bg_rhs(k,*Y[:3]),Y[2]],M0@Y[4:]+g*(M1@Y[4:])])
    S=solve_ivp(f,[np.log(t0),np.log(t)],np.concatenate([b.b,y]),method='DOP853',rtol=1e-11,atol=1e-24)
    return S.y[4,-1]
for k2 in (.01,.05,.1):
    b=BG(k2,1e-13); k,q,L=b.k,b.q,b.lam
    at=lambda s:-2*k*L*(1+k2)/(s-k2)*(1+s/q)
    sg=np.array([-.55,-.45,-.35,-.25]); t=1e-5
    num=np.array([first(b,s,t)/t for s in sg])
    ext=np.polyval(np.polyfit(sg,num*(sg-k2),1),-1)/(-1-k2)
    print('k2',k2,'rel err of (5.44) slope',np.round(num/at(sg)-1,5),'| extrapolated to -1:',ext,' -2k^3 lam/q =',-2*k**3*L/q)
