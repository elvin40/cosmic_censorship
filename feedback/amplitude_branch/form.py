"""Energy form F_eps. Static backgrounds: sign of F_1 against rate 1. Periodic: index of F_t, F_t(h), averaged operator, and feasibility of dF/dt - s F - 2(y'-y)^2 <= 0 on polynomials of degree DEG.
usage form.py NAME M NE K EPS"""
from common import *; from scipy.linalg import eigh; from scipy.optimize import minimize_scalar as ms; from scipy.interpolate import make_interp_spline as mis
a=sys.argv; s=BG(a[1],int(a[2]),int(a[3]),int(a[4]),float(a[5])); o=s.o; y=s.mean; one=np.ones(s.nx); st=s.nm[0]=='K'
Fs=np.array([s.F(i) for i in range(s.m+1)]); nb=lambda e,i:s.F(i,e)
def proj(F,v): return v-one*(one@F@v)/(one@F@one)                       # best constant
print(a[1:],'kappa %.4f'%s.kap,'min over x<0.98 of B-x: per phase',np.round((s.B-o.x)[::max(1,s.m//8)][:,o.x<.98].min(1),4))
for deg in (12,20,30):
    c=2*o.x-1; P=np.polynomial.legendre.legvander(c,deg); G=s.VT.T@(s.w[:,None]*s.VT)+np.outer(y,y); g=P.T@G@P; o_=[]
    for i in range(0,s.m,max(1,s.m//8)):
        f=P.T@Fs[i]@P; e=eigh(f,g)[0]; h=proj(Fs[i],s.hs[i]); f0,f1=P.T@nb(0,i)@P,P.T@s.b(i)@P; ec=1/np.max(eigh(-f1,f0)[0]) if eigh(f0,g)[0][0]>0 else np.nan         # F_eps>=0 iff eps<=ec
        o_.append((s.ts[i]/s.H,(e<0).sum(),e[0],h@Fs[i]@h/(h@G@h),ec))
        if st: break
    print(' degree %d: phase, negative directions of F_1, lowest eigenvalue, F_1(h) (best constant) both relative to |tau|^2+y^2, eps_c with F_eps>=0 iff eps<=eps_c: '%deg,' | '.join('%.2f %d %.4f %.4f %.4f'%r for r in o_),flush=True)
    if st: continue
    dF=mis(s.ts,np.einsum('ji,tjk,kl->til',P,Fs,P),k=7).derivative()(s.ts); r=[]
    for i in range(0,s.m,max(1,s.m//32)):
        n=P.T@((y@s.L[i])-y); f=P.T@Fs[i]@P; fu=lambda q:eigh(dF[i]-q*f-2*np.outer(n,n),g)[0][-1]; z=ms(fu,bounds=(-60,60),method='bounded',options=dict(xatol=1e-6)); r.append((z.fun,z.x))
    r=np.array(r); print('   min over s of the largest eigenvalue of dF/dt-sF-2(y\'-y)^2 over 32 phases: range [%.3f,%.3f], phases feasible %d; optimal s range [%.2f,%.2f]'%(r[:,0].min(),r[:,0].max(),(r[:,0]<1e-6).sum(),r[:,1].min(),r[:,1].max()),flush=True)
for e in (0.,.05,.1,.25,.5,.75,1.):
    A=np.trapezoid(s.L0+e*s.Bk,s.ts,axis=0)/s.H; w=np.linalg.eigvals((A-A[0])[1:,1:]); w=w[np.argsort(-w.real)]; f=P.T@(np.trapezoid(np.array([nb(e,i) for i in range(s.m+1)]),s.ts,axis=0)/s.H)@P
    print(' averaged operator, eps %.2f: rates'%e,np.round(w[:4],4),'negative directions of the averaged F (degree 30) %d, lowest %.4f'%((lambda q:((q<0).sum(),q[0]))(eigh(f,g)[0])),flush=True)
print(rss())
