"""smallest range ln(v_max/v_min) of data (p=0 below v_min) for which min J<0, as a function of D"""
from qprime import *;from qprime import _c
def mj(T,D,n=160):
    dt=T/n;t=-T+dt*(np.arange(n)+.5);b=9
    for a in (.05,.3,.6): b=min(b,minimize(J,np.exp(a*t),args=(t,D),jac=True,method='L-BFGS-B',options=dict(maxiter=3000)).fun)
    _c.clear();return b
for D in (3.25,3.5,4.,4.5,5.,6.,7.,8.,12.,20.):
    r=[]
    for n in (120,240):
        lo,hi=.3,12.
        for _ in range(14):
            m=(lo+hi)/2
            if mj(m,D,n)<0:hi=m
            else:lo=m
        r.append(hi)
    print('D',D,'T*',np.round(r,3),'ratio %.4g'%np.exp(r[1]),flush=True)
