# (1) k^2=0.5761 with other starts; (2) static profile: a stays bounded inward only if trivial.
import numpy as np, ss_spectrum as s
from numpy.polynomial import chebyshev as C
from scipy.integrate import solve_ivp
def tryk(k2,N,gap,deg,m):
    k=k2**.5; g=s.guess.__code__
    f=s.guess(k); xs=np.linspace(1e-3,f.t[-1],2000); G=f.sol(xs)[2]/xs-2*xs
    xe=xs[np.argmax(G<gap)] if (G<gap).any() else xs[-1]
    X=np.linspace(1e-3,xe,400); p=C.Chebyshev.fit(X,f.sol(X)[0],deg)
    sl=np.polyfit(xs[-200:],G[-200:],1); xc=-sl[1]/sl[0]
    o=s.ops(N,m*xc); H=p(o[0])-p(0)
    for it in range(25):
        R=np.r_[s.F(H,o)-k,H[0]]; J=np.zeros((N+2,N+2)); J[:-1,:-1]=s.jac(H,o); J[:-1,-1]=-1; J[-1,0]=1
        d=np.linalg.solve(J,-R); H=H+d[:-1]; k+=d[-1]
        if not np.isfinite(k) or abs(k)>3: return None
        if abs(d).max()<1e-12:
            ev=np.linalg.eigvals(s.jac(H,o)); return k*k,np.round(ev[np.argsort(-ev.real)][:5],4)
for k2 in (.5761319,.7656):
    seen=set()
    for N in (28,40,52):
        for gap in (.06,.12,.2):
            for deg in (6,9,12):
                r=tryk(k2,N,gap,deg,1.03)
                if r and abs(r[0]-k2)<.01 and N not in seen: seen.add(N); print(k2,N,gap,deg,r,flush=True)
for Q,a0 in ((.05,.1),(1e-3,.1),(.3,0.),(0,.1)):
    f=lambda y,z:[(1+z[1])*z[0],-(1+z[1])*(z[0]**2-z[1])]   # y=-log r
    e1=lambda y,z:z[1]+1e-9; e1.terminal=True
    e2=lambda y,z:z[1]-1e6; e2.terminal=True
    q=solve_ivp(f,[0,60],[-Q,a0],events=[e1,e2],rtol=1e-10,atol=1e-14)
    print("static theta0,a0",Q,a0,"-> a leaves [0,1e6] at r/r0 =",np.exp(-q.t[-1]),"a=",q.y[1,-1],"max a",q.y[1].max())
