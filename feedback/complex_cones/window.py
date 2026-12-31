"""Holomorphic cones K_Om+R V (halfplane.py), u=m(1+X^2)/X^2 or N(1+X^2)/X^2, X=x/rho_c, Om=lens of angle delta in w=asinh(X).
need = smallest delta (grid .05) for which the images of all sampled extreme rays are >=0 on the real interval modulo V (necessary for invariance); adm = lens angle through the nearest singularity of h at this phase, -al<Re w<w(1)+al (needed for holomorphic images).
K_Om can be invariant only if need<=adm. No continuation of the images is made. usage: window.py state [shifts from argmin rho_c]; without shifts 8 equidistant phases"""
from realcone import *; from bg import Bg; from scipy.interpolate import AAA; import warnings; warnings.filterwarnings('ignore')
AL_=(.02,.05,.1,.2,.4,.8); DE=np.round(np.arange(.1,1.3,.05),3); BN=dict(s1B='s1B',s2B='s2',s3B='s3',s4C='s4',s5B='s5',s3A='s3A',s4B='s4B',s2A='s2A',s5A='s5A')
def sing(w,f):
    P=[]
    for tol in (1e-9,1e-7): r=AAA(w,f,rtol=tol,max_terms=60); p,z=r.poles(),r.residues(); P.append(p[(abs(z)>1e-6*abs(f).max())&(p.imag>1e-3)])
    return np.array([z for z in P[0] if len(P[1]) and abs(P[1]-z).min()<.05])
nm=sys.argv[1]; sh=[float(v) for v in sys.argv[2].split(',')] if len(sys.argv)>2 else None
import realcone; q=C(nm,sh); b=Bg(BN[nm]); x=q.x; print('== %s H %.4f'%(nm,q.H),flush=True)
for i in q.ii:
    O,V,T,rc,th,a=q.ops(i); w,E=np.linalg.eig(T); e=E[:,abs(w).argmax()].real; W=np.arcsinh(x/rc); w1=W[-1]; X=x/rc; g=X**2/(1+X**2); z=x>.02*rc; j=int(round(i/q.c.n*b.nt))%b.nt; p=sing(np.arcsinh(b.x/rc),b.X[j]-b.X[j,0]); s=((i-q.c.i0)%q.c.n)/q.c.n*q.H
    for k in ('m','N'):
        if k=='N' and (th[1:-1]*th[2:]<0).any(): continue
        f=lambda y:((O[k]@y)[z].T/g[z]).T; v=f(V); me=max(onesign(f(e),v),onesign(-f(e),v))
        if me<=0: print('  shift %.2f %s: mode not >=0 modulo V (%.2f)'%(s,k,me),flush=True); continue
        o=[]
        for al in AL_:
            ps=p[(p.real>-al)&(p.real<w1+al)]; adm=min(np.angle((ps+al)/(w1+al-ps)),default=np.pi); ze=lambda w:np.log((w+al)/(w1+al-w)); s0=np.linspace(ze(0.)-1.5,ze(w1)+1.5,24); need=None; mg=None
            for de in DE[::-1]:
                U=1/np.cosh(np.clip(np.pi*(ze(W)[:,None]-s0[None])/2/de,-300,300)); U/=U.max(0); Y=f(T@q.lift(O[k],U*g[:,None])); t=[onesign(y,v) for y in Y.T if np.isfinite(y).all()]
                if min(t)<=0: break
                need,mg=de,min(t)
            o.append('al %.2f need %s (margin %s) adm %.2f%s'%(al,need,None if mg is None else round(float(mg),3),adm,' <<' if need and need<=adm else ''))
        print('  shift %.2f %s mode %.2f, V %s | '%(s,k,me,'changes sign' if v.min()*v.max()<0 else 'one sign')+' ; '.join(o),flush=True)
