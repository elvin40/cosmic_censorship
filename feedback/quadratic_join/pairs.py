"""(1) Doob identity for the true operator: d/dt int rho^2 b z = - iint b(x)K(x,y)z(y)(rho(x)-rho(y))^2, z=v-cV_x. Share of negative jump measure and of negative measure b z, everywhere and for x,y>1.5 rho_c.
(2) exact solutions as direct solution R: C=|b(W)|/min_c int|b||W-cV_x| for W=(x h_x)_x (rate 0). usage: pairs.py names"""
from base import *
for nm in sys.argv[1:]:
    s=Hp(nm,96); b=s.b; o=[]; E=[]
    print(nm,'H %.2f'%s.R.H)
    for tt in np.r_[-.85,-.7,-.55,-.4]*s.R.H: o.append(int(np.argmin(abs(s.tau-tt))))
    o+=[int(np.argmin(abs(s.tau-t))) for t in (-3,-2.5,-2,-1.5,-1,-.5,0,.5)]
    for k in sorted(set(o)):
        f=s.F[k]; C,z=s.coh(k,s.v[k]); B=s.B[k]*np.sign(s.B[k]@z); J=B[:,None]*f['K']*z[None]; X=s.x/f['rc']; out=X>1.5; m=B*z
        sh=lambda M:-M[M<0].sum()/abs(M).sum(); Jo=J[np.ix_(out,out)]; W=b.o.D@(s.x*f['hx'])
        print('  tau %+6.2f zero/rc %6.2f | share of negative J: all %.3f, outside %.3f (outside carries %.1e of |J|) | negative b z: all %.3f, outside %.3f | C(E2) %.4f, C(v) %.3f'%(s.tau[k],zero(b,f)/f['rc'],sh(J),sh(Jo),abs(Jo).sum()/abs(J).sum(),sh(m),sh(m[out]),s.coh(k,W)[0],C),flush=True)
