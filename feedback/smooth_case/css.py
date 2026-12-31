"""Self-similar solutions, orbit of the planar system in l=log|z| (THEOREM 2.3 B3): rho=th r/r, H=r th phi/th r, th=z d/dz. z<0 inside, z>0 outside.
th rho=rho[(1-P^2-q H^2 rho(1-q rho))/q-rho], th H=-rho H-k/q+H[P^2+q H^2 rho(1-q rho)]/q, P=k+q rho H.
Use X=rho H=th phi. Marginally trapped: rho=0 with X != 0. Regular outgoing cone u=0 at r>0: (rho,H)=(1/q,-k)."""
import numpy as np
from scipy.integrate import solve_ivp
def f(l,y,k):
    r,H=y;q=1-k*k;P=k+q*r*H;S=q*H*H*r*(1-q*r); return [r*((1-P*P-S)/q-r),-r*H-k/q+H*(P*P+S)/q]
def ext(k,C,e=1e-6):          # leave the cone node: rho=e, 1-kH = s1*e + C*e^kappa (sign convention: C=0 is the analytic curve)
    q=1-k*k;kap=k*k/q; s1=-(1+k*k)*q/(k*k*(1-2*k*k))/q          # 1-w=p(1+k^2)q/(k^2(1-2k^2)) with p=-rho (FEEDBACK 3.2.5); q kept from there below
    s1=-(1+k*k)*q/(k*k*(1-2*k*k)); y0=[e,(1-s1*e-C*e**kap)/k]
    a=lambda l,y,k:y[0]-1e-9; a.terminal=True; b=lambda l,y,k:abs(y[1])-1e6; b.terminal=True
    s=solve_ivp(f,[0,400],y0,args=(k,),events=[a,b],rtol=1e-10,atol=1e-13,method='LSODA'); y=s.y[:,-1]
    return 'regular cone u=0' if abs(y[0]-1/q)<1e-4 and abs(y[1]+k)<1e-4 else 'marginally trapped sphere' if abs(y[1])>1e3 else 'other %s'%np.round(y,4), s
if __name__=='__main__':
    for k2 in (.1,.2,.3,1/3,.4,.45,.57613):
        k=np.sqrt(k2);q=1-k2; J=np.array([[ (f(0,[1/q+(1e-6 if j==0 else 0),-k+(1e-6 if j==1 else 0)],k)[i]-f(0,[1/q-(1e-6 if j==0 else 0),-k-(1e-6 if j==1 else 0)],k)[i])/2e-6 for j in range(2)] for i in range(2)])
        print('k2 %.5f'%k2,'eigenvalues at (1/q,-k):',np.round(np.linalg.eigvals(J),4),'node expansion check: residual of invariance',end=' ')
        e=1e-4;s1=-(1+k2)*q/(k2*(1-2*k2)); d=f(0,[e,(1-s1*e)/k],k); print('%.1e'%abs(-k*d[1]/d[0]-s1))
        print('   ',{C:ext(k,C)[0] for C in (-10,-3,-1,-.3,-.1,-.03,0,.03,.1,.3,1,3,10)},flush=True)
