import numpy as np, sys
from cone_eps import *
import warnings; warnings.filterwarnings('ignore')
from numpy.polynomial import chebyshev as C
def cheb(B):
    m=len(B); M=np.zeros((m,m))
    for k in range(1,m+1): c=C.cheb2poly([0]*k+[1]); 
    # shifted Chebyshev T_k(2Z-1) without constant term
    out=[]
    for k in range(1,m+1):
        p=np.polynomial.Polynomial(C.cheb2poly([0]*k+[1]))(np.polynomial.Polynomial([-1,2])).coef
        out.append(sum(p[j]*B[j-1] for j in range(1,k+1)))
    return np.array(out)
def opt(ep,m,N,xmax,sgn=1,a0=None):
    T,y=setup(ep,N,xmax); B=cheb(basis(y,ep,m)); F=lambda a:sgn*theta(ep,y,*np.einsum('k,kjn->jn',a,B))[0]
    a=np.zeros(m); 
    if a0 is not None: a[:len(a0)]=a0
    d=.1
    for it in range(80):
        f0=F(a); J=np.array([(F(a+1e-5*np.eye(m)[k])-f0)/1e-5 for k in range(m)]).T
        if not np.isfinite(J).all(): break
        r=linprog(np.r_[np.zeros(m),-1],A_ub=np.c_[-J,np.ones(len(f0))],b_ub=f0,bounds=[(-d,d)]*m+[(None,None)])
        if r.status: d/=2; continue
        an=a+r.x[:m]; fn=F(an); tn=fn.min()
        dl=1/(3*0+1)
        if np.isfinite(tn) and tn>f0.min()+1e-7: a=an; d=min(d*1.5,1)
        else: d/=3
        if d<1e-7: break
    f=F(a); al=y[1]/y[0]-np.einsum('k,kn->n',a,B[:,1]); return f.min(),a,al.min()>0,f
if __name__=='__main__':
    for ep in [0,.3,.6,1,1.5,2,3,4,5]:
        s=f'eps={ep}: '
        a=None
        for m,N in [(3,60),(6,80),(9,120)]:
            t,a,ok,f=opt(ep,m,N,20,1,a); s+=f' m={m}: max min theta={t:.4f} ({ok});'
        a=None
        for m,N in [(3,60),(6,80)]:
            t,a,ok,f=opt(ep,m,N,20,-1,a); s+=f' trapped: min max theta={-t:.4f} ({ok});'
        print(s,flush=True)
