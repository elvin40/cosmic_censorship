"""(F) on the adversarial backgrounds of adv.py: smallest eigenvalue of D_h relative to e^K K_2 at arrival V=1, hats clustered at the last ray. K_2 = D_0 on the same grid."""
import sys;sys.path[:0]=['../order_proof','../review_scan']
from qform import *
import red,two
for p in (.95,.98):
    t=np.linspace(0,1,81);xs=1-np.exp(-t*8)*(1-t);xs[-1]=1.;xs=np.unique(np.r_[xs,p]);A,_=form(p,0,4,xs);e,U=sl.eigh(A[1:,1:],norm(xs)[1:,1:]);u=np.r_[0,U[:,0]]
    for N in (101,201,401):
        s=np.linspace(0,1,N);v=1-(1-s)*(1-.75*s);v[-1]=1.;h=np.interp(v,xs,u);s0=two.thr(v,h)
        c=np.r_[.2,.5,.75,.88,.93,.96,.98,1.];F=np.array([np.interp(v,np.r_[0,c],np.eye(9)[k]) for k in range(1,9)]);n=8
        B=two.mat(two.resp(v,0*h,F,False)[2][:,0,-1],n)
        for x in (.6,.9,.99,.999):
            q=two.resp(v,h*s0*x,F,False);D=two.mat(q[2][:,0,-1],n);K=q[1][-1,-1];w,X=sl.eigh(D,B);print(p,N,x,'K %.3f'%K,'eig D/(e^K K2)',np.round(w[:3]*np.exp(-K),4),'code',q[0],flush=True)
