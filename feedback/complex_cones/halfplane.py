"""Cones of holomorphic functions. Om = lens around [0,1] in w=asinh(x/rho_c): zeta=log((w-A)/(B-w)), |Im zeta|<delta, A=-al, B=w(1)+al. K_Om={u holomorphic on Om, real on the real axis, Re u>=0 on Om}+R V.
Extreme rays of K_Om: 1/cosh(pi(zeta-s)/(2 delta)), s real (sum of the Herglotz kernels of s+i delta and s-i delta).
Necessary condition tested here, without continuation off the real axis: the image of each extreme ray under sigma*T is >=0 on (0,1] modulo V. u = p, N(1+X^2)/X^2, m(1+X^2)/X^2, X=x/rho_c. usage: halfplane.py names"""
from realcone import *
DE=(.1,.2,.4,.8,1.2,1.5); AL_=(.1,1.,3.)
def run(nm):
    q=C(nm); x=q.x; print('== %s H %.4f'%(nm,q.H),flush=True)
    for i in q.ii:
        O,V,T,rc,th,a=q.ops(i); w,E=np.linalg.eig(T); e=E[:,abs(w).argmax()].real; W=np.arcsinh(x/rc); w1=W[-1]; X=x/rc; g=(X**2/(1+X**2)); z=x>.02*rc
        for k in 'pNm':
            if k=='N' and (th[1:-1]*th[2:]<0).any(): continue
            wt=np.ones(q.nx) if k=='p' else g; f=lambda y:(O[k]@y)[z]/wt[z]; v=f(V); me=max(onesign(f(e),v),onesign(-f(e),v)); o=[]
            if me<=0: print('  phase %.3f %s: the mode is not >=0 modulo V (%.2f): excluded for each delta'%(i/q.c.n,k,me),flush=True); continue
            for al in AL_:
                for de in DE:
                    ze=lambda w:np.log((w+al)/(w1+al-w)); s0=np.linspace(ze(0.)-1.5,ze(w1)+1.5,30); U=1/np.cosh(np.clip(np.pi*(ze(W)[:,None]-s0[None])/2/de,-300,300)); U/=U.max(0); P=q.lift(O[k],U*wt[:,None]); err=abs((O[k]@P)[z]/wt[z][:,None]-U[z]).max(0); ok=err<1e-2; J=T@P[:,ok]
                    t=np.array([onesign(f(y),v) for y in J.T]); tm=np.array([onesign(-f(y),v) for y in J.T]); o.append((al,de,int(ok.sum()),round(float(t.min()),3),int((t>=0).sum()),int(((tm>=0)&(t<0)).sum())))
            good=[r for r in o if r[2]==r[4]]; print('  phase %.3f %s: mode %.2f | (al,delta,rays,min margin,in sigma K,in -sigma K):'%(i/q.c.n,k,me),o,'| all rays pass on the real axis:',[r[:2] for r in good],flush=True)
if __name__=='__main__': [run(n) for n in sys.argv[1:]]
