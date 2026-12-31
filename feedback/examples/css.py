"""Smooth self-similar interiors h=k t+f(x) in dimension D: Newton for (f,k), modes = eigenvalues of the linearization on polynomials, continuation in D. A pair of eigenvalues crossing the imaginary axis (not 0) would give small-oscillation echoing solutions (Hopf bifurcation) near that D."""
from dss import *; import json,sys
def newton(o,f,k,it=60,tol=1e-11):
    n=o.nx
    with np.errstate(all='ignore'):
        for _ in range(it):
            F,L=rhs(o,f[None],True); R=np.r_[k-F[0],0.]; r=abs(R).max()
            if not np.isfinite(r): return None
            if r<tol: return f,k
            J=np.zeros((n+1,n+1)); J[:n,:n]=-L[0]; J[:n,n]=1; J[n,:n]=1/n
            try: d=-np.linalg.solve(J,R)
            except np.linalg.LinAlgError: return None
            a=min(1,2*np.ptp(f)/max(abs(d[:n]).max(),1e-300)); q=np.linalg.norm(R)
            for _ in range(12):
                g=f+a*d[:n]; kk=k+a*d[n]
                if np.linalg.norm(kk-rhs(o,g[None])[0])<(1-.1*a)*q: break
                a/=2
            else: return None
            f,k=g,kk
            if np.ptp(f)<1e-3: return None
def spec(o,f):
    F,L=rhs(o,f[None],True); e=np.linalg.eigvals(L[0]); b,g,gb=geo(o,f[None]); a=(o.N-1)*(g/gb)[0,-1]-(o.N-1); return e[np.argsort(-e.real)],a
if __name__=='__main__':
    o=X(28); r=np.random.default_rng(0); S={}
    for s in range(3000):
        m=r.integers(1,5); f=r.normal(size=m+1)@np.stack([np.cos(np.pi*j*o.x) for j in range(m+1)])*r.choice([.5,1,2]); q=newton(o,f,r.uniform(0,1))
        if q and q[1]>0: S.setdefault(round(q[1]**2,5),[0,q]); S[round(q[1]**2,5)][0]+=1
    good=[]
    for K in sorted(S):
        f,k=S[K][1]; oo=o; v=[]; es=[]
        for n in (40,52):
            p=X(n); z=newton(p,oo.ev(p.x)@f,k)
            if z is None: break
            f,k=z; oo=p; v.append(k*k); es.append(spec(p,f))
        if len(v)<2 or abs(v[0]-v[1])>1e-5: print('K',K,'hits',S[K][0],'not confirmed'); continue
        c=[e for e in es[1][0][:16] if min(abs(e-es[0][0]))<1e-4]; good.append((f,k)); np.savez('sol/css_K%.4f.npz'%v[1],f=f,k=k,nx=52); print('K %.8f hits %d <a> %.4f  converged eigenvalues'%(v[1],S[K][0],es[1][1]),np.round(c,4),flush=True)
    for f0,k0 in good if len(sys.argv)<2 else ():
        print('--- branch from K=%.6f'%(k0*k0))
        for Ds in (np.arange(4,3.19,-.1),np.arange(4,10.01,.25)):
            f,k,p=f0,k0,X(52); prev=None
            for D in Ds:
                es=[]; ok=True; z=(f,k); pp=p
                for n in (40,52):
                    q=X(n,D-2.); z=newton(q,pp.ev(q.x)@z[0],z[1])
                    if z is None: ok=False; break
                    pp=q; es.append(spec(q,z[0]))
                if not ok: print('D %.2f stop'%D); break
                f,k=z; p=q; c=np.array([e for e in es[1][0][:20] if min(abs(e-es[0][0]))<2e-3 and e.real>-.6]); print('D %.2f K %.5f <a> %.4f'%(D,k*k,es[1][1]),np.round(c,3),flush=True)
