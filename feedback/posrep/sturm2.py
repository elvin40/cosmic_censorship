"""Domination s d_s A(r) >= 0 at fixed radius fails near the center when the central field has a stationary point near the arrival time. Datum sin 12v on [0,V], amplitude fixed at .9 of the threshold of [0,1]."""
from sturm import *
f=lambda v:np.sin(12*v);v,vp=lin(1.,401);s=thr(v,vp,f(v))*.9
def q(V,N):
    v,vp=lin(V,N);e=1e-3;P=[ray(v,vp,s*(1+t)*f(v)) for t in (-e,e)];R=np.linspace(.02,.5,200)*V;a,b=(CS(p[0],p[2])(R) for p in P);D=(b-a)/(2*e)/a;k=int(np.argmin(D));K=[np.log(p[3][-1]/V) for p in P];return D[k],R[k]/V,a[k]/a[-1],(K[1]-K[0])/(2*e)/K[0]
o=[(q(V,401),V) for V in np.r_[np.linspace(.62,.70,17),np.linspace(.88,.98,21)]];o.sort();print([(round(float(V),3),float('%.3g'%z[0])) for z,V in o[:4]])
V=o[0][1]
for N in (401,801,1601): print(N,'V %.3f min s dA/ds / A = %.4g at r/V=%.3f, A/A(V)=%.2e; kappa/K=%.4f'%((V,)+q(V,N)),flush=True)
