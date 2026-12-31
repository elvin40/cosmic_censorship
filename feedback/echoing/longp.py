"""Attempt to break rate>=2<a>: long periods (3 P0, 4 P0, 6 P0) and larger amplitude at 2 P0."""
from rates import *
def job2(a):
    f,A,b=a; P=f*P0; n=int(300*max(1,f)); U=np.arange(n)*P/n; c=A*np.cos(2*np.pi*U/P)+b*A*np.cos(6*np.pi*U/P+.7); S=march(c,P,L=70.)
    if S is None: return a,'no interior'
    C=cone(S); a0=C['a'].mean(); r=rate2(S,a0,.02,K=int(8*f),tm=30.); nk=naked(C,P); av,mi=crit(S); return a,'<a> %.4f max mu %.3f | rate %.4f %.4f err %.0e ratio %.4f |'%(a0,(1-S['gb']/S['g']).max(),*r,r[0]/2/a0),*nk,'mean a1',np.round(av,3),'min',np.round(mi,2)
def safe2(a):
    try: return job2(a)
    except Exception as e: return a,repr(e)[:90]
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(8) as p:
        for r in p.imap(safe2,[(f,A,b) for f in (2,3,4,6) for A in (.5,1.,1.4,1.8) for b in (0,.15)]): print(*r,flush=True)
