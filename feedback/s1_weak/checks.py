# Checks for S1_WEAK.md. Small ODE / geometry tests, not proofs.
import numpy as np
rng=np.random.default_rng(1)

# 1. Pedal domain of a convex body: tilt at the cone, exact flat ray lengths, absence of an earlier cut point.
# plane body D: arc r=exp(K phi), phi in [-pi-e,0], closed by its chord; the body is D x [-L,L].
def body(K):
    psi=np.arctan(1/K); e=0.5*psi
    ph=np.linspace(-np.pi-e,0,4001); r=np.exp(K*ph)
    P=np.c_[r*np.cos(ph),r*np.sin(ph)]
    # outward normal on the arc: tangent angle ph+psi, minus 90 degrees
    N=np.c_[np.cos(ph+psi-np.pi/2),np.sin(ph+psi-np.pi/2)]
    return ph,P,N
for K in (1.,3.,8.):
    ph,P,N=body(K)
    supp=(N@P.T).max(1); own=(N*P).sum(1)
    convex=np.max(supp-own)/1.0                 # 0 iff every arc point is a support point
    tilt=own/np.linalg.norm(P,axis=1)           # cos(alpha) = 1/sqrt(1+K^2)
    # origin is interior: chord passes above 0
    a,b=P[0],P[-1]; y0=a[1]+(b[1]-a[1])*(0-a[0])/(b[0]-a[0])
    # ray from z=rho*theta with direction -theta... reaches P*c/2 at time |P|c/2
    c=1e6*np.exp(K*(np.pi+0.5)); z=c*own[:,None]*0
    X=c*P; rho=(X*N).sum(1)                      # support function
    # position z on dB: z=rho*N ; hits the cone at X/2 at time |X|/2
    z=rho[:,None]*N; t=np.linalg.norm(X/2-z,axis=1); err=np.max(abs(t/np.linalg.norm(X/2,axis=1)-1))
    k=(X/2-z)/t[:,None]                          # unit direction of the ray
    U=10.; w=X/np.linalg.norm(X,axis=1)[:,None]
    rate=(1-(k*w).sum(1))/2                      # d/ds of u=(t-r)/2
    print(f"K={K}: support defect {convex:.1e}, cos tilt {tilt.min():.4f}..{tilt.max():.4f} (1/sqrt(1+K^2)={1/np.sqrt(1+K*K):.4f}), chord height {y0:.2e}, cone-hit error {err:.1e}, length per unit u min {1/rate.max():.3f} (1+K^2={1+K*K})")

# 2. For ANY domain: the smallest touching sphere gives a ray in each direction w with cos tilt >= cos(theta0,w).
worst=9
for _ in range(2000):
    th=rng.normal(size=(4000,3)); th/=np.linalg.norm(th,axis=1)[:,None]
    A=rng.normal(size=(6,3))*rng.uniform(0,2.5); rho=np.exp(sum(np.sin(th@a+i) for i,a in enumerate(A))*rng.uniform(0,1.2))
    z=rho[:,None]*th; th0=th[rho.argmin()]
    w=rng.normal(size=3); w/=np.linalg.norm(w)
    if th0@w<.05: continue
    m=z@w>0; s=(z[m]**2).sum(1)/(2*z[m]@w); i=s.argmin(); cos=z[m][i]@w/np.linalg.norm(z[m][i])
    worst=min(worst,cos-th0@w)
print("2: min of cos(tilt)-cos(theta0,w) =",worst,"(must be >= 0 up to the grid)")

# 3. Generator ODE: alpha'=-R alpha - S conj(beta), beta'=-R beta - S conj(alpha), p=a R, p'=a|S|^2.
#    Identity: D'=-(conj(S)/R)*T-type identity, |beta'|^2/p^2 = flux; good generators have energy <= 9f+small.
def run(kind,v=1e4,d=10.,n=20001):
    u=np.linspace(0,d,n); h=u[1]-u[0]
    if kind=="noise":
        c=rng.normal(size=(12,2)); S0=sum((c[j,0]+1j*c[j,1])*np.exp(1j*rng.uniform(-60,60)*u/d) for j in range(12))
    else: S0=sum(rng.normal()*np.exp(-((u-rng.uniform(0,d))/rng.uniform(.02,1))**2)*np.exp(1j*rng.uniform(0,6)) for _ in range(5))
    S0*=10**rng.uniform(-1,1.4)/v/np.sqrt(d)*np.sqrt(v)/3
    f=lambda y,S:np.array([-y[2]/a(y)*y[0]-S*np.conj(y[1]),-y[2]/a(y)*y[1]-S*np.conj(y[0]),a(y)*abs(S)**2])
    a=lambda y:np.sqrt(abs(y[0])**2-abs(y[1])**2)
    y=np.array([v,0,1.],complex); fl=en=0
    for i in range(0,n-2,2):
        k1=f(y,S0[i]);k2=f(y+h*k1,S0[i+1]);k3=f(y+h*k2,S0[i+1]);k4=f(y+2*h*k3,S0[i+2])
        fl+=2*h*abs(k1[1])**2/y[2].real**2; en+=2*h*a(y)**2*abs(S0[i])**2
        y=y+2*h/6*(k1+2*k2+2*k3+k4)
        if y[2].real>50 : break
    return fl,en,y[2].real
R=[run(k) for k in ["noise","pulse"]*60]
good=[(f,e,p) for f,e,p in R if p<=2]; bad=[(f,e,p) for f,e,p in R if p>2]
print("3: generators with p<=2:",len(good)," max energy/flux =",max(e/f for f,e,p in good))
print("   generators with p>2 :",len(bad)," min flux/v =",min(f for f,e,p in bad)/1e4 if bad else None)
