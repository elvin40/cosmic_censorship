"""Smooth self-similar interiors: refine zeros of C(k^2), solve for the fixed point of the Bondi flow, spectrum by complex step (own linearization, frozen background ray), sign changes of d_u h."""
import sys; sys.path[:0]=['<repo>/feedback']
import numpy as np, mpmath as mp
from evo import Ops
from scipy.integrate import solve_ivp
from multiprocessing import Pool
import cscan2
def zero(br):
    a,b=br; fa=cscan2.C(a)
    for _ in range(34):
        m=(a+b)/2; fm=cscan2.C(m)
        if fm*fa>0:a=m
        else:b=m
    return (a+b)/2
def prof(K,o,L=22):
    k=K**.5;q=1-K;kap=K/q;a=1/K;e=1e-4
    f=lambda l,y:[kap*(1-y[0])+y[1]*y[0]*(a*y[0]**2+2*y[0]-1),-y[1]-y[1]**2*(1+2*y[0]+a*y[0]**2),y[1],y[1]*y[0]/k]
    s=solve_ivp(f,[-np.log(1-e),L],[kap*e/2,1/e-(2-K)/(2*q),0,0],rtol=1e-12,atol=1e-14,method='DOP853',dense_output=True)
    l=np.r_[np.geomspace(-np.log(1-e),1,20000),np.linspace(1,L,40000)[1:]]; w,p,R,ph=s.sol(l); x=np.exp(R-R[-1]); return np.interp(o.x,np.r_[0,x],np.r_[0,ph+w/k])
def F(o,h,gb0): b,g,gb=o.geo(h); return .5*((gb-o.x*gb0)*(o.D@h)+o.x*(o.B@g)*b)
def Lop(o,h):
    gb0=o.geo(h)[2][-1]; return F(o,h,gb0),np.array([F(o,h+1e-30j*e,gb0).imag/1e-30 for e in np.eye(o.N)]).T,gb0/2
def newton(o,h):
    h=h-h[0]
    for _ in range(40):
        k,K,a=Lop(o,h); r=k-k[0]
        # the condition d_T h=const at fixed x; ray R moves with the perturbed gb there, gb0=gb(h)[-1] perturbation included
        J=K.copy(); dg=np.array([o.geo(h+1e-30j*e)[2][-1].imag/1e-30 for e in np.eye(o.N)]); J-=.5*np.outer(o.x*(o.D@h),dg)
        J=(J-J[0])[1:,1:]; d=np.linalg.solve(J,-r[1:]); h=h.copy(); h[1:]+=d*min(1,.5/abs(d).max())
        if abs(d).max()<1e-10: break
    return h,abs(r).max(),abs(d).max()
def sc(v,t=1e-4): s=np.sign(v[abs(v)>t*abs(v).max()]); return int((np.diff(s)!=0).sum())
def job(a):
    K,N=a; o=Ops(N); h,r,d=newton(o,prof(K,o)); k,M,al=Lop(o,h); b,g,gb=o.geo(h); mu=1-gb/g; w=np.linalg.eigvals(M/al); w=w[np.argsort(-w.real)]
    y=np.linspace(0,1,2000); duh=o.ev(k/al+o.x*(o.D@h),y); hx=o.ev(o.D@h,y); i=np.where(np.diff(np.sign(duh)))[0]
    # non-symmetry content: F'(0) sign test needs only rates; print rates > -0.2
    return K,N,r,(k[0]/al)**2,mu[-1],mu.max(),w[w.real>-.7][:9],sc(duh),y[i],sc(hx)
if __name__=='__main__':
    br=[(.33,.34),(.57,.58),(.695,.70),(.765,.767),(.806,.814),(.837,.844)]
    with Pool(9) as P:
        z=[1/3]+P.map(zero,br[1:]); print('zeros of C:',z,flush=True)
        for r in P.imap(job,[(K,N) for K in z for N in (48,64,96,128)]): print('k2 guess %.8f N %3d res %.0e k2 %.7f mu(cone) %.5f max %.4f rates %s | sign changes d_u h %d at x=%s, h_x %d'%(r[0],r[1],r[2],r[3],r[4],r[5],np.round(r[6],4),r[7],np.round(r[8],4),r[9]),flush=True)
