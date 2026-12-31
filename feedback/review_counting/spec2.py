"""n=1 with the matching-point artifact removed, and n=6,7."""
from spec import *
def zero(n,a,b,p0): f=lambda ka:mism(ka/(1+ka),p0)*p0**(-ka); r=brentq(f,n+a,n+b,xtol=1e-13); return r/(1+r)
print('mismatch/p0^kappa for kappa in (0,1),(1,2) at p0=.03,.01,.003:')
for ka in (.85,.904,.96,1.02,1.044,1.1,1.36): K=ka/(1+ka); print('  kappa %.3f K %.5f'%(ka,K),*['%+.3f'%(mism(K,p0)/p0**ka) for p0 in (.03,.01,.003)])
for n in (1,6,7):
    K=zero(n,.2,.5,.02); print('n',n,'K %.10f'%K)
    S=np.linspace(-.004,2.2,900)+1e-6
    for p0,M in ((.02,45),(.012,35)):
        v=W(K,S,p0=p0,M=M).real; r=[brentq(lambda s:W(K,[s],p0=p0,M=M)[0].real,S[i],S[i+1],xtol=1e-11) for i in range(899) if v[i]*v[i+1]<0]
        print('  p0 %.3f M %d real rates'%(p0,M),np.round(r,6),'winding:',*['H %g: %.4f (%.2f)'%(H,*box(K,-.02,2.5,H,N,p0=p0,M=M)) for H,N in ((3,800),(12,1500))],flush=True)
