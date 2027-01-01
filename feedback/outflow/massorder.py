"""Nonlinear test: sign of M(c,r)=d/ds m(s h; ray c, radius r) at fixed ray label and fixed area radius, exact first-order series of the reference code.
M = m1-(dm/dr along the ray) r1.  Data: random (sums of bumps, polynomials), amplitude = fraction of the regular range (largest s with a regular run, bisection). Second direction: dtheta=w theta, w=exp(-(r/.5)^2) (added mass near the center).
usage: massorder.py n_data N"""
import sys,os; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../refcode']; os.environ.setdefault('NUMBA_NUM_THREADS','2'); os.environ.setdefault('NUMBA_CACHE_DIR','/tmp/nbcache_outflow')
import numpy as np, ref
def prof(rng,v):
    if rng.random()<.5:
        h=np.zeros_like(v)
        for _ in range(rng.integers(1,5)): c=rng.uniform(0,1); w=rng.uniform(.04,.4); h+=rng.normal()*np.exp(-((v-c)/w)**2)
    else: h=np.polynomial.chebyshev.chebval(2*v-1,rng.normal(size=rng.integers(2,8)))
    return h/np.ptp(h)
def reg(v,vp,h): A,E,C,T,l,n=ref.go(v,vp,h,jump=1e9); return l>=len(v)-1 and np.nanmax(C[:,8])<.01
def test(v,vp,h,dh):
    A,E,C,T,l,n=ref.go(v,vp,[h,dh],store=2,jump=1e9); N=len(v); r=A[:,1]; m=A[:,3]; y=v[::2]
    with np.errstate(all='ignore'):
        i=np.arange(len(y))[:,None]*2; j=np.arange(N)[None]; ok=j>=i+8
        R=np.where(j>=i,r[:,0],np.nan); Mm=np.where(j>=i,m[:,0],np.nan); dr=np.gradient(R,axis=0); dm=np.gradient(Mm,axis=0); M=m[:,1]-dm/dr*r[:,1]; q=np.where(ok&(m[:,0]>1e-7*np.nanmax(Mm)),M/m[:,0],np.nan)
    k=np.unravel_index(np.nanargmin(q),q.shape); mu=np.nanmax(2*Mm/np.where(R>0,R,np.nan)); return q[k],y[k[0]],v[k[1]],mu,np.nanmax(C[:,8]),np.nanmean(q<0), 2*m[k[0],0,k[1]]/r[k[0],0,k[1]]
if __name__=='__main__':
    nd,N=int(sys.argv[1]),int(sys.argv[2]); v,vp=ref.lin(1.,N); xi=np.r_[0,1/v[1:]]; cum=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])/2*np.diff(v))]; bad=0; out=[]
    for s in range(nd):
        rng=np.random.default_rng(s); h=prof(rng,v); lo,hi=0.,40.
        for _ in range(22): c=(lo+hi)/2; lo,hi=(c,hi) if reg(v,vp,c*h) else (lo,c)
        for f in (.2,.7,.97):
            H=f*lo*h; th=H-cum(H)*xi; th[0]=0; t2=th*np.exp(-(v/.5)**2); d2=t2+cum(t2*xi)
            a=test(v,vp,H,H); b=test(v,vp,H,d2); out.append((s,f,a[0],b[0],a[3],a[4],a[5],b[5]))
            if a[0]<0: print('datum %d fraction %.2f: min M/m amplitude %.3e at cone %.3f ray %.3f mu there %.3g (max mu %.3f, error %.1e, share M<0 %.1e)'%(s,f,*a[:3],a[6],a[3],a[4],a[5]),flush=True)
    o=np.array(out)
    for f in (.2,.7,.97): w=o[o[:,1]==f]; print('N %d fraction %.2f: data %d | amplitude: M<0 somewhere in %d, smallest M/m %.3e | mass near the center: M<0 somewhere in %d, smallest %.3e | max mu median %.3f, error max %.1e'%(N,f,len(w),(w[:,2]<0).sum(),w[:,2].min(),(w[:,3]<0).sum(),w[:,3].min(),np.median(w[:,4]),w[:,5].max()))
