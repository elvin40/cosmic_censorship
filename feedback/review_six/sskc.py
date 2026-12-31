"""Smooth self-similar exterior theta_K: position of the trapped sphere. (1-W)theta'=W(a theta+zeta), a'=(1+a)(theta^2-a), zeta'=-a zeta-theta, W'=W(a-1)."""
import numpy as np
from scipy.integrate import solve_ivp
for K in (.02,.05,.1,.2,.3,1/3,.4,.45,.6):
    k=K**.5;o=[]
    for s0 in (1e-6,1e-7):
        a1=(1+K)*(1/K-K);z1=K*k-1/k;t1=(a1/k+z1)/(1-2*K)
        f=lambda s,y:[y[3]*(y[1]*y[0]+y[2])/(1-y[3]),(1+y[1])*(y[0]**2-y[1]),-y[1]*y[2]-y[0],y[3]*(y[1]-1)]
        e=lambda s,y:y[1]-1e7
        e.terminal=True
        r=solve_ivp(f,(s0,3),[1/k+t1*s0,K+a1*s0,-k+z1*s0,1+(K-1)*s0],method='DOP853',rtol=1e-11,atol=1e-12,events=e);o.append((r.t[-1],r.y[1,-1],r.y[0,-1]))
    print('K %.4f kappa %.3f'%(K,K/(1-K)),'trapped at s* = %.6f / %.6f (two starts), a there %.1e, theta %.1f'%(o[0][0],o[1][0],o[0][1],o[0][2]))
