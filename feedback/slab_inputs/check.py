"""Checks for SLAB_INPUTS.md.
1. Regge-Wheeler (l=2, M=1): ingoing pulse sin(lam(v-v0)) on [-1,1], launched at u=-v0 (r~v0), amplitude at the
   horizon (u large) / initial amplitude of d_v psi, for several v0 and lam. Expected: independent of v0, ->1 as lam grows.
2. Slab integral of W = (1/r) <u>^-d + r^(-1-d), r=(v0-u)/2+1: first part ->0, second bounded.
3. Raychaudhuri on a Killing horizon with a pulse of size eps: time until the expansion reaches -1."""
import numpy as np
def rstar_inv(rs):
    # r-2 = x, rs = r+2ln(r/2-1); Newton in y=ln(x/2)
    y=np.where(rs>4,np.log(np.maximum(rs,4.)/2),(rs-2)/2)
    for _ in range(60):
        f=2+2*np.exp(y)+2*y-rs; y=y-f/(2*np.exp(y)+2)
    return 2*np.exp(y)              # x=r-2
def transmit(v0,lam,h):
    nv=int(round(2/h)); v=v0-1+h*np.arange(nv+1); s=v-v0
    c=np.where(abs(s)<1,np.exp(1-1/np.maximum(1-s**2,1e-12)),0)
    psi=c*np.sin(lam*s)/lam; d0=np.linalg.norm(np.diff(psi))
    u=-v0
    while u<v0+30:                  # psi=0 on v=v0-1; psi_uv=-V psi/4
        un=u+h; vm=(v[1:]+v[:-1])/2; x=rstar_inv((vm-(u+h/2))/2); r=x+2
        V=x/r*(6/r**2-6/r**3); new=np.zeros_like(psi)
        k=h*h/8*V
        for j in range(nv): new[j+1]=new[j]+psi[j+1]-psi[j]-k[j]*(psi[j+1]+new[j])
        psi=new; u=un
    return np.linalg.norm(np.diff(psi))/d0
if __name__=="__main__":
    res={}
    for lam in (2,8,24):
        for v0 in (25,50,100,200):
            h=0.02 if lam<24 else 0.01
            res[lam,v0]=transmit(v0,lam,h); print(f"lam={lam} v0={v0} transmitted/initial={res[lam,v0]:.4f}",flush=True)
    for lam in (2,8,24): assert abs(res[lam,200]-res[lam,100])<0.02
    assert abs(res[24,200]-1)<abs(res[2,200]-1)
    d=0.5
    for v0 in (1e2,1e3,1e4,1e5):
        u=np.concatenate([-np.geomspace(v0,1e-3,40000),np.geomspace(1e-3,v0,40000)]); r=(v0-u)/2+1
        u2=v0-np.geomspace(1e-6,2*v0,80000)[::-1]; r2=(v0-u2)/2+1
        print(v0,"radiation part",np.trapezoid(1/r2/(1+abs(u2))**d,u2),"static part",np.trapezoid(r2**(-1-d),u2))
    kap=0.25
    for eps in (1e-2,1e-4,1e-6):
        th,t,dt=0.,0.,1e-3
        while th>-1: th+=dt*(kap*th-th*th/2-(eps**2 if t<2 else 0)); t+=dt
        print("eps",eps,"time to expansion -1:",round(t,1),"2/kappa*log(1/eps) =",round(2/kap*np.log(1/eps),1))
