"""Derivative in the amplitude on an exact echoing solution. Data: h = Z on the cone of phase q (x<=1 from the stored solution, x>1 from its analytic series at C, x<=xR). Reference code refcode/ref.py with first Taylor coefficient in s.
Prints, per ray y (v=y at the center): K, dK=s d_sK, ratio dK/(2(e^K-1)) (ordering needs >=1), and the smallest value over all labels v>=y, interior and v>V. Also S=(d_y+d_v)K. args: n phase N"""
import sys,os; sys.dont_write_bytecode=True
import numpy as np
n=int(sys.argv[1]);q=float(sys.argv[2]);N=int(sys.argv[3]);D=os.path.dirname(os.path.abspath(__file__));P=D+'/../third';os.chdir(P);sys.path[:0]=[P,D+'/../refcode']
from scipy.interpolate import CubicSpline
import ref
from load import ser,sample
if n==3:
    from twom import loadm; s,u=loadm('sol/P3c_K48.npz')
else:
    from load import load; s,u=load('sol/'+{1:'thr_two',2:'second_K64'}[n]+'.npz')
H=u[-1]; i=int(round(q*s.nt))%s.nt; xg=np.r_[0,np.sort((1-np.cos(np.pi*(np.arange(300)+.5)/300))/2),1]; i0=i
hh=sample(s,u,xg)[0][i0]; cc=[z[i0,0] for z in s.cone(s.split(u)[2][:,None],H)[0]]; a=s.info(u)['a']; xR=1.15
sp=CubicSpline(xg,hh); f=lambda x:np.where(x<1,sp(np.minimum(x,1)),ser(cc,1-x))
v,vp=ref.clus(xR,N,1.,1e-7,.8); h=f(v)
def arr(z):                                            # label reached by the last regular cone
    q_=ref.go(v,vp,z*h[None],store=0,jump=.7); return q_[4]
sc=1.
if n==1:                                               # one growing mode: tune the amplitude so that the singular ray is v=1 (discretization error only)
    lo,hi=1-3e-3,1+3e-3
    for _ in range(44):
        z=(lo+hi)/2
        if arr(z)>=N-1: lo=z
        else: hi=z
    sc=lo; print('tuned amplitude minus 1: %.2e'%(sc-1))
A,E,C,T,last,m=ref.go(v,vp,np.array([sc*h,sc*h]),store=1,jump=.7)
# labels v = r/r_C(start); V: refine as last arrival
K=ref.Klog(A[:,0].transpose(1,0,2).reshape(2,-1),np.tile(vp,A.shape[0])).reshape(2,A.shape[0],-1)
c=last//2; ys=v[::2]; Vs=1.; print('solution',n,'phase',q,'N',N,'<a> %.5f H %.5f'%(a,H),'last cone y=%.9f'%v[last],'active',m,'max|c| %.1e'%np.nanmax(C[:c+1,8]),flush=True)
np.savez(D+'/zl%d_%g_%d.npz'%(n,q,N),v=v,K=K[:,:c+1],last=last,m=m,act=C[:c+1,7],cons=C[:c+1,8])
be=a/(1-a); out=[]
for j in range(1,c+1):
    e=1-ys[j]
    if e<=0: break
    n_=int(C[j,7]); k=K[:,j,2*j:n_]; r=k[1]/(2*np.expm1(k[0])); r=np.where(k[0]>1e-3,r,np.nan); vv=v[2*j:n_]; ex=vv>1+.02*e; ii=np.nanargmin(r) if np.isfinite(r).any() else 0
    out.append((e,k[0][0],k[1][0],r[0],r[ii],(vv[ii]-1)/e,np.nanmin(r[ex]) if ex.any() else np.nan))
out=np.array(out); L=-np.log(out[:,0])*1/(1-a)
print(' t       1-y       K       dK        ratio   min ratio (at (v-1)/(1-y))   min for v>V   dK*(1-y)^(lam/(1-a))')
lam={1:2.67407,2:2.87742,3:3.0925}[n]
for t in np.arange(0,{1:12.5,2:9,3:14}[n],.25*H/ (1 if n==1 else 2)):
    j=np.searchsorted(L,t)
    if j<len(out): e,k0,k1,r0,rm,wh,rx=out[j]; print('%6.2f %.2e %7.3f %.3e %.3e %.3e (%.2f) %.3e  %.3f'%(L[j],e,k0,k1,r0,rm,wh,rx,k1*e**(lam/(1-a))))
print(' smallest ratio over all labels and cones %.4f ; for v>V %.4f'%(np.nanmin(out[1:,4]),np.nanmin(out[1:,6])),flush=True)
