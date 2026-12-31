"""(H4), l(psi0)>0 for psi0 with N=X^2/(1+X^2), shift .7, lam_B."""
from halfmap import *
for key in ('2','3','4','5'):
    c=CN(key); s=c.s; i=c.ph(.7); S,N,m=ops(c,i,step(-1.,1.5,12.)); X=s.x/c.rc[i]; psi=np.linalg.pinv(np.vstack([N,s.mean]),rcond=1e-10)[:,:s.nx]@(X**2/(1+X**2)); a=S@psi; v=S@shift(s,i); xs=np.linspace(.4,2.5,43)*c.rc[i]; ev=s.o.ev(xs); a,v=ev@a,ev@v; p,q=v>.3*v.max(),v<.3*v.min(); print('sol',key,'S(V)>0 for X in %.2f..%.2f, <0 in %.2f..%.2f'%(xs[p][0]/c.rc[i],xs[p][-1]/c.rc[i],xs[q][0]/c.rc[i],xs[q][-1]/c.rc[i]),'l(psi0)/(|A+||A-(V)|) = %.3f'%((a[p].mean()*-v[q].mean()+a[q].mean()*v[p].mean())/(abs(a[p].mean())*-v[q].mean())))
