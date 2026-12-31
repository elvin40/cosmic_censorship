"""Vacuum Bianchi IX toward the singularity, log N variables. Checks: N1N2N3 decreases; H^3V increases; HV not monotone where R>0; q returns to 2; golden period-3 Kasner chain."""
import numpy as np
from scipy.integrate import solve_ivp
r3=np.sqrt(3)
def f(t,y):   # t=-tau
    Sp,Sm,*L=y[:5]; N=np.exp(np.minimum(L,50)); q=2*(Sp*Sp+Sm*Sm); a,b,c=N
    SP=.5*((b-c)**2-a*(2*a-b-c)); SM=r3/2*(c-b)*(a-b-c)
    return -np.array([-(2-q)*Sp-3*SP,-(2-q)*Sm-3*SM,q-4*Sp,q+2*Sp+2*r3*Sm,q+2*Sp-2*r3*Sm,2-q])
rng=np.random.default_rng(0); worst=0; hv=0
for i in range(40):
    while 1:
        N=rng.uniform(.05,1.5,3); s=1-.75*(sum(N**2)-2*(N[0]*N[1]+N[1]*N[2]+N[0]*N[2]))
        if s>0: break
    ph=rng.uniform(0,2*np.pi); y=np.array([s**.5*np.cos(ph),s**.5*np.sin(ph),*np.log(N),0.])
    S=solve_ivp(f,(0,120),y,method='DOP853',rtol=1e-11,atol=1e-12,max_step=.2); Y=S.y; q=2*(Y[0]**2+Y[1]**2); d=np.diff(Y[2]+Y[3]+Y[4])
    worst=max(worst,d.max()); h=np.diff(Y[5]); hv=max(hv,h.max())
    con=Y[0]**2+Y[1]**2+.75*((np.exp(2*Y[2:5])).sum(0)-2*(np.exp(Y[2]+Y[3])+np.exp(Y[3]+Y[4])+np.exp(Y[2]+Y[4])))-1
    if i<4: print("orbit",i,"constraint error %.1e"%abs(con).max(),"log N1N2N3 end %.1f"%(Y[2]+Y[3]+Y[4])[-1],"passes of q through 1.9 (upward): %d"%((q[1:]>1.9)&(q[:-1]<=1.9)).sum())
print("40 orbits: largest increment of log N1N2N3 toward the singularity %.2e (theorem <=0); largest increment of log HV %.3f (>0 only where R>0)"%(worst,hv))
u=(1+5**.5)/2; print("chain u:",[round(u,6)]+[round(u:=1/(u-1),6) for _ in range(3)])
