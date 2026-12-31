"""Control of the fit of the non-smooth term: k-family interior, theta(y), y=log(r/r_C)<0, fitted by polynomial + C|y|^kappa against the ODE limit. Also the exact threshold K=1/3 (C=0)."""
import numpy as np
from scipy.integrate import solve_ivp
for K in (.05,.1,.2,.3,.33,1/3,.4,.45):
    kap=K/(1-K); e=1e-4; q=1-K; f=lambda l,y:[kap*(1-y[0])+y[1]*y[0]*(y[0]**2/K+2*y[0]-1),-y[1]-y[1]**2*(1+2*y[0]+y[0]**2/K),y[1]]
    s=solve_ivp(f,[-np.log(1-e),30],[kap*e/2,1/e-(2-K)/(2*q),0],rtol=1e-12,atol=1e-16,method='DOP853',dense_output=True)
    l=np.linspace(.5,30,200001); w,p,L=s.sol(l); y=L-s.y[2,-1]-s.y[1,-1]           # log(r/r_C)<0
    m=(l>16)&(l<18); lim=np.mean(((1-w[m])-(1+K)*q/(K*(1-2*K))*p[m])/p[m]**kap)     # ODE limit after removing the linear term
    win=.35; Yq=-win*(1-np.cos(np.pi*(np.arange(200)+.5)/200))/2; th=np.interp(Yq,y,w)
    out=[]
    for d in (6,10): A=np.column_stack([np.polynomial.chebyshev.chebvander(2*Yq/win+1,d),abs(Yq)**kap,abs(Yq)**(1+kap)]); c=np.linalg.lstsq(A,1-th,rcond=None)[0]; out.append(c[d+1])
    print('k^2=%.4f kappa=%.3f coefficient of |y|^kappa in 1-k theta: ODE limit %.5f, fit degree 6, 10: %.5f %.5f'%(K,kap,lim,*out))
