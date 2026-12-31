"""Test of atoms/mass.py for m>0. (i) linear exact solution phi=A sin(kr)/(kr) cos(w t), w^2=k^2+m^2, u=t-r=2y, r=v-y. (ii) strong field: mass law on the last ingoing ray, dM/dr=r^2[(1-mu)phi_r^2+m^2 phi^2]*2/2 with M=2m, convergence. (iii) self-convergence of K(V,V)."""
import sys;sys.path.insert(0,'../atoms');import numpy as np,mass as MM
from scipy.interpolate import CubicSpline as CS
for m in (2.,10.,20.):
    o=[]
    for N in (101,201,401):
        v=np.linspace(0,1,N);k,A=5.,1e-4;w=np.hypot(k,m);r=v;c,s=np.cos,np.sin
        H=lambda u,r:A/k*(k*c(k*r)*c(w*(u+r))-w*s(k*r)*s(w*(u+r)));T,mx=MM.mevo(v,H(0,v),0*v,0,m*m);y=v[:,None];ex=H(2*y,v[None]-y);d=np.triu(np.ones((N,N),bool));o.append(abs(T[5]-ex)[d].max()/A)
    print('m',m,'linear solution, max error of h / A at 101,201,401:',['%.2e'%x for x in o])
for m in (2.,5.,10.):
    for x in (.6,.95):
        e=[];Ks=[]
        for N in (101,201,401,801):
            v=np.linspace(0,1,N);h=v*np.exp(-((v-.45)/.15)**2)+.1
            if N==101: s=MM.mthr(np.linspace(0,1,161),(lambda q:q*np.exp(-((q-.45)/.15)**2)+.1)(np.linspace(0,1,161)),m*m)
            T,mx=MM.mevo(v,x*s*h,0*v,0,m*m);R=T[0,:,-1];p=T[1,:,-1];om=np.exp(T[3,:,-1]-T[2,:,-1]);M=R*(1-om);j=np.arange(0,int(.9*N));yy=v[j];dR=CS(yy,R[j])(yy,1);dp=CS(yy,p[j])(yy,1);rhs=CS(yy,R[j]**2*(om[j]*dp**2/dR+m*m*p[j]**2*dR)).antiderivative()(yy);e.append(abs(M[j]-M[0]-rhs).max()/abs(M).max());Ks.append(T[4,-1,-1])
        print('m',m,'s/s*',x,'sup mu %.3f'%mx,'mass law rel. error 101..801:',['%.1e'%q for q in e],'K(V,V)',['%.6f'%q for q in Ks],flush=True)
