"""gamma-bar on the past cone from the published Fourier table of gr-qc/0304070 (2 U^2 = zeta^2), and k-family orbits."""
import numpy as np
from scipy.integrate import solve_ivp
Up=[0.2962634507+0.0905094329j,-0.00901909339-0.02200156878j,-0.002037853110+0.00159029448j,2.55305777e-4+1.73238389e-4j,1.1239071e-5-3.6797294e-5j]
Vf=[-5.177664e-4+3.157186e-4j]
avg=lambda c:2*sum(abs(z)**2 for z in c)
D=3.445452402; g=2*avg(Up); e=2*avg(Vf)
print('CH: 2<V^2>=%.6e eps=%.6e (published 1.4710439e-6)'%(e,e/(1-e))); assert abs(e/(1-e)-1.4710439e-6)<2e-12
print('past cone: gamma-bar=2<U^2>=%.6f  eps=%.6f  1-gb=%.6f'%(g,g/(1-g),1-g))
U=lambda t:2*sum((z*np.exp(2j*np.pi*(2*k+1)*t/D)).real for k,z in enumerate(Up))
t=np.linspace(0,D,2001); print('max U^2=%.4f max|zeta|=%.4f'%((U(t)**2).max(),2**.5*abs(U(t)).max()))
# (a^-2)' = (1+2U^2)a^-2 - 1 unstable forward: integrate backward to the periodic solution
s=solve_ivp(lambda x,y:-((1+2*U(-x)**2)*y-1),[0,10*D],[.7],rtol=1e-11,atol=1e-12,dense_output=True)
y=s.sol(9*D+t)[0]; mu=1-y; print('mu range %.4f..%.4f  <mu/(1-mu)>=%.6f'%(mu.min(),mu.max(),np.trapezoid(1/y-1,t)/D))
# k-family: orbit from the regular center; does it reach the cone w=1,p=0?
for K in (.1,.3,1/3,.45,.576132,.7,.9,1.1,1.5):
    q=1-K;ka=K/q;x=1e-4
    f=lambda n,Y:[ka*(1-Y[0])+Y[1]*Y[0]*(Y[0]**2/K+2*Y[0]-1),-Y[1]-Y[1]**2*(1+2*Y[0]+Y[0]**2/K)]
    ev=lambda n,Y:abs(Y[0])-1e6; ev.terminal=True
    r=solve_ivp(f,[-np.log1p(-x),14],[K*x/2/q,1/x],method='LSODA',rtol=1e-11,atol=1e-14,events=ev)
    w,p=r.y[:,-1]; n=r.t[-1]; print('k^2=%.4f end n=%.2f w=%.8f p=%.2e (1-w)/p=%.4g max w=%.5f'%(K,n,w,p,(1-w)/p,r.y[0].max()))
