"""(a) source formula 1.2 against complex-step L h - F(h), random h and threshold; signs. (b) norm-only closure numbers of 5.2, own code, two degrees. (c) barrier: exact expansion check in rationals."""
import sys; sys.dont_write_bytecode=True
import numpy as np, sympy as sp
from cones import F,vt,forms,y,wq,bgrun,state,Ops
rng=np.random.default_rng(5); o=Ops(64); x=o.x; md_min=9
for i in range(200):
    c=rng.normal(size=7)/np.arange(1,8)**1.5; h=np.polynomial.chebyshev.chebvander(2*x-1,7)[:,1:]@c; h*=rng.uniform(.2,2)/abs(h).max()
    b,g,gb=o.geo(h); Lh=F(o,h*(1+1e-30j)).imag/1e-30; lhs=Lh-F(o,h)
    md_x=2*(g/gb)/gb*np.r_[0,(o.J@(gb*x*x*b*b))[1:]/x[1:]**2]                        # mdot/x
    I=o.J@md_x; gam=gb/gb[-1]; gd=-gam*(I[-1]-I); S=gd*(o.D@h)+(o.D@gd)*x*b; md_min=min(md_min,md_x.min()); e=abs(lhs-S).max()/abs(S).max()
    if i==0: E=0
    E=max(E,e)
print('(a) source formula, 200 random profiles: max rel error %.1e, min mdot/x %.1e'%(E,md_min))
from energy import setup
for n in (0,1,2,3):
    for M,deg in ((48,16),(64,28),(96,40)):
        S=setup(n,M); o=S['o'];h=S['h'];L=S['L']; w=y*y*(1-y); _,Nh,N,v=forms(o,h,w); nh=h@Nh@h; e=h/np.sqrt(nh); src=F(o,h*(1+1e-30j)).imag/1e-30-F(o,h)
        a1=h@Nh@src/nh; V=np.polynomial.legendre.legvander(2*o.x-1,deg)[:,1:]
        for u in (v/np.sqrt(v@N@v),): V=V-np.outer(u,u@N@V)
        V=V-np.outer(h-v*(h@N@v)/(v@N@v),h@Nh@V)/nh; g,U=np.linalg.eigh(V.T@N@V); k=g>1e-11*g[-1]; Z=V@U[:,k]/np.sqrt(g[k]); B=Z.T@N@L@Z; be=np.linalg.eigvalsh((B+B.T)/2)[-1]
        hh=h-v*(h@N@v)/(v@N@v); l=(Z.T@N@(L@hh-src)+(hh@N@L@Z))/np.sqrt(nh); tau=np.linalg.norm(Z.T@N@src)/np.sqrt(nh)
        print('(b) n %d M %d deg %d: a1 %.3f beta %.3f |l| %.3f tau %.3f | a1-beta-2sqrt(|l|tau) %.3f'%(n,M,deg,a1,be,np.linalg.norm(l),tau,a1-be-2*np.sqrt(np.linalg.norm(l)*tau)))
K,u,p,ep,s_v,s_u,f2,k2,X=sp.symbols('K u p e s_v s_u f2 k2 X'); w=1+u; N=w*(w*w/K+2*w-1); Q=1+2*w+w*w/K
print('(c) N+uQ =',sp.collect(sp.expand(N+u*Q),u))
s=sp.symbols('s'); Xu=-s_u/s_v*X; print('(d) 1/s bulk coefficient:',sp.simplify(2*s_v*f2*Xu**2+2*s_u*k2*X**2+2*(k2*s_v+f2*s_u)*Xu*X))
