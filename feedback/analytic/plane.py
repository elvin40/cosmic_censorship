"""Complex amplitudes. sigma = s^2 = rho*exp(i*alpha) in units of the threshold. For each alpha: smallest rho at which the complexified scheme breaks down: max over arriving rays of |K| >= Kb, or overflow. Two values of Kb and two grids."""
import numpy as np,sys,ser,ev_lines as EL
from multiprocessing import get_context
def mx(v,h,s):
    try: C,_=ser.run(v,(s*h).astype(complex)[:,None],False,len(v)-1)
    except ZeroDivisionError: return np.inf
    a=np.abs(C);return a.max() if np.all(np.isfinite(a)) else np.inf
def job(a):
    k,N=a;R,f=EL.L()[k];v=np.linspace(0,R,N);h=f(v+1e-300);h=h*EL.thr(v,h,1e-9);o=[]
    for al in np.array([0,.02,.05,.1,.2,.35,.5,.75,1.])*np.pi:
        w=np.exp(.5j*al);r=.9;p=mx(v,h,r**.5*w);pr=[p]
        z=[]
        for Kb in (3.,6.):
            r=.9
            while r<60 and mx(v,h,r**.5*w)<Kb: r*=1.06
            lo,hi=r/1.06,r
            if r<60:
                for _ in range(12):
                    m=(lo+hi)/2
                    if mx(v,h,m**.5*w)<Kb: lo=m
                    else: hi=m
            z.append(hi)
        o.append('%.2fpi: %.3f %.3f'%(al/np.pi,*z))
    return '%s %d rho(|K|=3), rho(|K|=6): '%(k,N)+' | '.join(o)
if __name__=='__main__':
    with get_context('fork').Pool(5) as P:
        for r in P.imap(job,[(k,N) for N in (201,401) for k in ('control','pair','rand1','rand3','ker')]): print(r,flush=True)
