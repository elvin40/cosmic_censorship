"""(a) scattering length of the ADJOINT solution against that of the direct one (frozen core, no potential): phase fit of the leading pair on a long grid."""
from exactop import *
Fz=FrozenX(900,24.)
for g in (.2,.3,.4,.5):
    A,D=Fz.scaled(g); w=np.linalg.eigvals(A); w=max(w.real); F=lu_factor(A-(w+1e-9)*np.eye(Fz.N-1)); r=np.ones(Fz.N-1); l=r.copy()
    for _ in range(6): r=lu_solve(F,r); r/=abs(r).max(); l=lu_solve(F,l,trans=1); l/=abs(l).max()
    y=np.log(Fz.X[1:-1]); z=ze(g); o=[]; q=np.sqrt(max(2*(le(g)-w)/l2(g),0))
    for u in (r[1:]*D[1:]*np.exp(-(z-1)*y),l[1:]/D[1:]/Fz.q[1:-1]*np.exp(z*y)):
        j=(y>6)&(y<16); M=np.c_[np.sin(q*y[j]),np.cos(q*y[j])]; c=np.linalg.lstsq(M,u[j],rcond=None)[0]; d=-np.arctan2(c[1],c[0])/q; p=np.pi/q; d=d-p*np.round((d-scat(g))/p); o.append((d,abs(M@c-u[j]).max()/abs(u[j]).max()))
    print('g %.2f edge-eigenvalue %.5f wavenumber %.3f | delta from the ODE %.3f, direct %.3f (fit error %.1e), adjoint %.3f (%.1e) | adjoint-direct %.3f, 2 sqrt(g/3)=%.3f'%(g,le(g)-w,q,scat(g),*o[0],*o[1],o[1][0]-o[0][0],2*np.sqrt(g/3)),flush=True)
