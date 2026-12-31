# Christodoulou k-self-similar interior: mean oscillation of theta = d_r(r phi) at scale l around the singular cone,
# and I_p = int osc(l)^p dl/l over 0<l<1 (l in units of the radius of the cone section).
# Regularised ODE (z=r, N=nu/nu_0, w=N-z, dz=w ds) derived from d_u theta = mu/(1-mu) |nu|/r (theta-phi).
import numpy as np
from scipy.integrate import solve_ivp
def run(k):
    z0=1e-4; N0=1.; a=k/(2*N0)
    def f(s,y):
        T,w,psi,mu,z=y; N=w+z; q=mu/(1-mu)
        Ts=k-q*N*psi/z
        return [Ts,w*(q*N/z-1),Ts-w*psi/z,w*((1-mu)*psi**2-mu)/z,w]
    y0=[k*z0/N0,N0-z0,a*z0,a*a*z0**2/3,z0]
    S=25/k**2+30
    sol=solve_ivp(f,[0,S],y0,method='LSODA',rtol=1e-11,atol=1e-14,dense_output=True)
    T,w,psi,mu,z=sol.y; s=sol.t
    zs=z[-1]
    s=np.linspace(0,S,400001); Y=sol.sol(s); T,w,psi,mu,z=Y
    # log x, x=1-z/zs : d log x/ds = -w/(zs-z); late: rate -(1-k^2)
    lx=np.empty_like(s); good=(1-z/zs)>1e-7; lx[good]=np.log(1-z[good]/zs)
    i=np.where(good)[0][-1]; lx[i:]=lx[i]-(1-k*k)*(s[i:]-s[i])
    L=lx[::-1]; Th=T[::-1]                       # increasing scale
    M=Th[0]; V=0.; Vs=[0.]
    for j in range(1,len(L)):                    # dM=Th-M, dV=(Th-M)^2-V in log scale
        h=L[j]-L[j-1]; t=.5*(Th[j]+Th[j-1])
        m=t+(M-t)*np.exp(-h); mm=.5*(m+M); V=(t-mm)**2+(V-(t-mm)**2)*np.exp(-h); M=m; Vs.append(V)
    V=np.array(Vs); dl=np.diff(L); mid=lambda q:float(np.sum(.5*(q[1:]+q[:-1])*dl))
    return psi[-1]*k, mu[-1]*(1+k*k)/k**2, np.sqrt(V.max())/k, [mid(V**(p/2)) for p in (2,3,4)], mu.max()
print("k     psi_end*k mu_end/exact sup_osc/k   I_2     I_3     I_4   (1-k^2)/2  sup mu")
for k in (.55,.4,.3,.2,.1,.05):
    a,b,c,I,m=run(k); print(f"{k:4.2f}  {a:8.5f} {b:9.5f} {c:9.4f} {I[0]:8.4f}{I[1]:8.4f}{I[2]:8.4f} {(1-k*k)/2:8.4f} {m:9.5f}")
    assert abs(a-1)<1e-3 and abs(b-1)<1e-3
