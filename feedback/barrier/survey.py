"""All multipliers with rate above the essential bound, for eps=0 (test field) and eps=1, two resolutions."""
from cases import *; from multiprocessing import Pool
def job(q):
    nm,d,X=q
    try:
        b=make(nm,X,d)
        if not b.ok: return nm+' no interior'
        a,c0,r=Lam(b); be=.85*min(a/(1-a),1.); ess=a-be*(1-a); out='%-14s d=%.3f <a>=%.4f c0/<a>=%.3f 1-<a>=%.3f ess=%.3f |'%(nm,d,a,c0/a,1-a,ess)
        for P,e in zip(b.map(be,(0.,1.)),(0,1)):
            z=np.linalg.eigvals(P); z=z[np.argsort(-abs(z))]; l=np.log(z.astype(complex))/b.H; l=l[(l.real>ess+.012)&(l.imag>-1e-9)][:4]; out+=' eps%d: '%e+' '.join('%.4f'%w.real+('' if abs(w.imag)<1e-9 else '%+.2fi'%w.imag) for w in l)+' |'
        return out
    except Exception as ex: return nm+' '+repr(ex)[:80]
if __name__=='__main__':
    with Pool(6) as p:
        for r in p.imap(job,[(n,d,12.) for n in PATH+ROUGH+CSS for d in (.04,.02)],1): print(r,flush=True)
