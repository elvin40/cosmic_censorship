"""Sign of the energy form on the amplitude perturbation dh=h+const; identity dE/dT=-kappa psi_T(1)^2 on self-similar backgrounds."""
from quadratic import *; from css576 import guess,newton
for k2 in (1/3,.57613,.69688):
    o=Ops(48); h,_,_=newton(o,guess(k2,o)); h=h-h[0]; k,a,Kg=lin(o,h,np.eye(48),(1,1,1)); L=Kg/(-a); E,p,wq,F2=Eform(o,h); Ps=psimat(o,h); kap=-a
    v=[(c,float(f@E@f/(wq@(p@f)**2))) for c in np.linspace(-3,3,25) for f in [h+c]]; b=min(v,key=lambda q:q[1]); f=np.cos(3*o.x+.4); g=L@f-f     # scaled psi grows by e^{T} relative to actual: actual=e^{-T}scaled
    print('k2 %.4f min over const of E[h+c]/int psi^2 = %.4f at c=%.2f | identity: 2E(f,f_T) %.8e, -kappa psi_T(1)^2 %.8e'%(k2,b[1],b[0],2*f@E@g if 0 else f@(E+E.T)@g,-kap*(Ps[-1]@g)**2))
for tag,T in ((TAGS[0],4.86),(TAGS[0],4.95),(TAGS[1],4.36)):
    B,S=bgrun(tag,128,Tend=7.5); K=kit(B,S,T,48); E,p,wq,F2=Eform(K['o'],K['h']); r=lead(K['P'])[1][:,0].real; q=lambda f:float(f@E@f/(wq@(p@f)**2)); print(tag[4:],T,'E[h] %.2f, E[growing mode] %.2f, E[shift] %.2f (relative to int psi^2)'%(q(K['h']),q(r),q(np.ones(48))))
