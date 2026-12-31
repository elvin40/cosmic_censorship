"""Exact Einstein-Rosen metric ds2=e^{2(g-psi)}(-dt2+dr2)+e^{2psi}dz2+r2 e^{-2psi}dphi2, psi = sum of exact free waves
of scale a_j=2^-j (focus r=0,t=0), g by quadrature. Null rays from the exact Hamiltonian p_t^2=p_r^2+V.
S2 = part of the shift even in psi (second order + 4th..); E = C-energy g(infinity)."""
import numpy as np,json,sys
from scipy.integrate import solve_ivp,quad
def psis(t,r,s,eps,N,al):
    a=2.0**-np.arange(N); q=(a+1j*t)**2+r*r; c=eps*s*a*np.exp(1j*al); w=q**-.5; w3=w/q
    return (c*w).real.sum(),(-c*1j*(a+1j*t)*w3).real.sum(),(-c*r*w3).real.sum()
def Vfun(psi,g,r,pz,pf): return pz*pz*np.exp(2*g-4*psi)+(pf*pf*np.exp(2*g)/r**2 if pf else 0)
def gamma0(t,r,*a):
    f=lambda x:x*(psis(t,x,*a)[1]**2+psis(t,x,*a)[2]**2)
    pts=np.r_[0,2.0**np.arange(-18,8.)]; pts=pts[pts<r]; pts=np.r_[pts,r,abs(t)] if abs(t)<r else np.r_[pts,r]
    pts=np.unique(pts); return sum(quad(f,x,y,epsabs=1e-13,epsrel=1e-10,limit=200)[0] for x,y in zip(pts[:-1],pts[1:]))
def shift(a,ray,rtol,T=4.):
    r0,pr,pz,pf=ray
    def rhs(t,y):
        r,p,g=y; ps,pt,prr=psis(t,abs(r),*a); prr*=np.sign(r); V=Vfun(ps,g,r,pz,pf); h=np.sqrt(p*p+V); v=p/h
        gt=2*r*pt*prr; gr=r*(pt**2+prr**2); A=pz*pz*np.exp(2*g-4*ps); B=V-A
        Vr=A*(2*gr-4*prr)+B*(2*gr-(2/r if pf else 0))
        return [v,-Vr/(2*h),gt+v*gr]
    g0=gamma0(-T,abs(r0),*a)
    s=solve_ivp(rhs,(-T,T),[r0,pr,g0],method='DOP853',rtol=rtol,atol=1e-14,max_step=.5)
    t=np.array(s.t); lw=[]; pm=0
    for ti,(r,p,g) in zip(s.t,s.y.T):
        ps=psis(ti,abs(r),*a)[0]; lw.append(ps-g+.5*np.log(p*p+Vfun(ps,g,r,pz,pf))); pm=max(pm,abs(ps))
    return np.array(lw)-lw[0],pm,(s.y[2,-1],gamma0(T,abs(s.y[0,-1]),*a)),s
if __name__=="__main__":
    eps=.05; rng=np.random.default_rng(3); T=4.; res=[]
    for N in (1,2,4,8,12):
        al=np.zeros(N); base=(1,eps,N,al); E=gamma0(0.,200.,*base); best=[0,0,0]; conv=0; gerr=0
        for k in range(60):
            m=rng.uniform(0,.999) if k%3 else 1-10**rng.uniform(-6,-1); b=2.0**-rng.uniform(0,N+1)*rng.choice([0,1]); 
            al=rng.uniform(0,2*np.pi,N) if k%2 else np.zeros(N)
            # flat line through (t=t0,|r|=b) with axial velocity m
            c=np.sqrt(1-m*m); X=-T*c; r0=np.hypot(X,b) if b else X; pr=c*X/r0 if b else c; pf=c*b
            o=[shift((s,eps,N,al),(r0,pr,m,pf),1e-10) for s in(1,-1)]
            fin=[x[0][-1] for x in o]; S2=abs(sum(fin)/2); S1=abs(fin[0]-fin[1])/2; pm=max(x[1] for x in o)
            En=gamma0(0.,200.,1,eps,N,al)
            best=[max(best[0],S2/En),max(best[1],S1/pm),max(best[2],max(abs(o[0][0]))/pm)]
            gerr=max(gerr,abs(o[0][2][0]-o[0][2][1]))
            if k%10==0: conv=max(conv,abs(shift((1,eps,N,al),(r0,pr,m,pf),1e-7)[0][-1]-fin[0]))
        row=dict(N=N,E_over_eps2=E/eps**2,max_S2_over_E=best[0],max_S1_over_sup=best[1],max_shift_over_sup=best[2],res_diff=conv,gamma_consistency=gerr)
        res.append(row); print(row,flush=True); json.dump(res,open('einstein_rosen.json','w'),indent=1)
