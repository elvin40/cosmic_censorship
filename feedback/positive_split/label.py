"""Label rule k(t,x_g)=0: the V_x term of the kernel becomes V_x(x)[M_w(x)1_{w<x}-M_w(x_g)1_{w<x_g}] (then the operator is not of Volterra type). For each time the label x_g that makes sup_x of the integral of the negative part smallest. usage: label.py names"""
from budget import *; from cone_kernel import kern; from scipy.integrate import cumulative_trapezoid as ct
for nm in sys.argv[1:]:
    b=mk(nm); o=b.o; x=b.x; N=320; l=np.linspace(np.log(.03*b.rc.min()),0,N); y=np.exp(l); dl=l[1]-l[0]; Ey=o.ev(y); w=y*dl; Wt=np.tril(np.ones((N,N)))*w; np.fill_diagonal(Wt,w/2); full=w.copy(); full[-1]/=2; R=[]
    for i in range(0,b.n,max(1,b.n//100)):
        h=b.c.at(np.array([(i+.5)/b.n]))[0]; th,G,B=(f[0] for f in o.fields(h[None])); ay,By,ty=Ey@(G/B-1),Ey@B,Ey@th; hx=Ey@(o.D@h); k3,c1,c2,Q,V=kern(y,ty,ay,By,y*hx); k3=np.nan_to_num(k3)
        I=np.r_[0,ct(2*ty*By,l)]; m=np.tril((I[:,None]-I[None])/By[:,None]); g=(1+ay)/(y*By); P1=np.r_[0,ct(g*I,l)]; P0=np.r_[0,ct(g,l)]; M=np.tril(((P1[:,None]-P1[None])-I[None]*(P0[:,None]-P0[None]))*y[None])   # M_w(x)
        K=np.tril((By/y**3)[:,None]*k3*y[None]); Vx=By/y**2*Q; q0=(np.maximum(-K,0)*Wt).sum(1).max(); L=(np.maximum(-np.tril((By/y**3)[:,None]*(c1[:,None]+c2[:,None]*m)*y[None]),0)*Wt).sum(1).max(); best=min(((np.maximum(-(K-Vx[:,None]*M[j][None]),0)*full).sum(1).max(),y[j]) for j in range(0,N,4)); R.append((q0,L,min(best[0],q0),best[1]))
    R=np.array(R); print('%-6s int over the (half) period of sup_x int k_-: label of the center %.2f (sup %.1f); without the V_x term %.2f (sup %.1f); best label at each time %.2f (sup %.1f)'%(nm,R[:,0].mean()*b.H,R[:,0].max(),R[:,1].mean()*b.H,R[:,1].max(),R[:,2].mean()*b.H,R[:,2].max()),flush=True)
