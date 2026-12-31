"""Full test for the holomorphic cone in the variable u=N(1+X^2)/X^2 modulo V: Re(image)>=0 on the boundary of the lens Om(al,delta), for all sampled extreme rays.
Continuation of nodal data: least squares in powers of the disk coordinate psi' of a larger lens Om'(al',.97 adm(al')) that contains no singularity of h, truncated SVD with tolerance tol. For each case the al' with the smallest control error is taken.
Control error = largest error for the functions 1/(w-p)+cc, p the singularities near Om', relative to their maximum on [0,w1], plus 1e-8 times the norm of the continuation matrix (assumed noise). usage: lens.py state shifts [variable N|m]"""
import sys; A_=sys.argv; nm,sh=A_[1],[float(v) for v in A_[2].split(',')]; var=A_[3] if len(A_)>3 else 'N'; sys.argv=[A_[0]]
from realcone import *; from bg import Bg; from scipy.interpolate import AAA; import warnings; warnings.filterwarnings('ignore')
def sing(w,f):
    P=[]
    for tol in (1e-9,1e-7): r=AAA(w,f,rtol=tol,max_terms=60); p,z=r.poles(),r.residues(); P.append(p[(abs(z)>1e-6*abs(f).max())&(p.imag>1e-3)])
    return np.array([z for z in P[0] if len(P[1]) and abs(P[1]-z).min()<.05])
q=C(nm,sh); b=Bg(dict(s1B='s1B',s2B='s2',s3B='s3',s4C='s4',s5B='s5',s3A='s3A',s4B='s4B',s5A='s5A')[nm]); x=q.x; print('== %s H %.4f nx %d, variable %s'%(nm,q.H,q.nx,var),flush=True); KD=90
for d,i in zip(sh,q.ii):
    O,V,T,rc,th,a=q.ops(i); w,E=np.linalg.eig(T); e=E[:,abs(w).argmax()].real; W=np.arcsinh(x/rc); w1=W[-1]; X=x/rc; g=X**2/(1+X**2); z=x>.05*rc; wz=W[z]; j=int(round(i/q.c.n*b.nt))%b.nt; p=sing(np.arcsinh(b.x/rc),b.X[j]-b.X[j,0]); f=lambda y:((O[var]@y)[z].T/g[z]).T; v=f(V)
    if onesign(f(e),v)<onesign(-f(e),v): e=-e
    ze=lambda w,al:np.log((w+al)/(w1+al-w)); adm=lambda al:min(np.angle((ps+al)/(w1+al-ps)),default=np.pi) if len(ps:=p[(p.real>-al)&(p.real<w1+al)]) else np.pi
    for al in (.05,.1,.2,.4):
        for de in np.arange(.25,adm(al)-.04,.05):
            s0=np.linspace(ze(0.,al)-1.5,ze(w1,al)+1.5,24); U=1/np.cosh(np.clip(np.pi*(ze(W,al)[:,None]-s0[None])/2/de,-300,300)); U/=U.max(0); Y=f(T@q.lift(O[var],U*g[:,None])); tr=min(onesign(y,v) for y in Y.T)
            if not tr>0: continue
            s=np.linspace(-5,5,60)+1j*de; wb=(-al+(w1+al)*np.exp(s))/(1+np.exp(s)); best=None
            for a2 in (.1,.15,.2,.3,.4,.6,.8,1.2):
                if a2<al*1.2: continue
                da=.97*min(adm(a2),1.5); psi=lambda w:np.tanh(np.pi*(ze(w,a2)-ze(w1/2,a2))/4/da)
                if abs(psi(wb.astype(complex))).max()>=1: continue
                A=psi(wz)[:,None]**np.arange(KD); B_=psi(wb.astype(complex))[:,None]**np.arange(KD)
                for tol in (1e-5,1e-6,1e-7,1e-8):
                    M=B_@np.linalg.pinv(A,rcond=tol); er=1e-8*abs(M).sum(1).max()
                    for pp in p[np.argsort(p.imag)][:4]: tf=lambda w:1/(w-pp)+1/(w-pp.conj()); er=max(er,abs(M@tf(wz)-tf(wb)).max()/abs(tf(wz)).max())
                    if best is None or er<best[0]: best=(er,a2,da,tol,M.real,abs(M@Y).max()/abs(Y).max())
            if best is None: continue
            er,a2,da,tol,M,_=best; cat=lambda y:np.r_[M@y,y]; vv=cat(v); t=[onesign(cat(y),vv) for y in Y.T]; print('  shift %.2f al %.2f delta %.2f (adm %.2f): real interval %.3f, lens: images %.3f, mode %.3f | control error %.0e (al\' %.2f, delta\' %.2f, tol %.0e)%s'%(d,al,de,adm(al),tr,min(t),onesign(cat(f(e)),vv),er,a2,da,tol,'  PASSES' if min(t)>0 and er<.05 else ''),flush=True)
