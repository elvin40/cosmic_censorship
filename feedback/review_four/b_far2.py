"""b_far objective (G/H) on scale-separated families: deep, ramp (ten decades), logp, log. Starts: random, and the lowest data of the earlier searches. b_far2.csv"""
import sys,os,importlib;import b_far as BF,b_deep as BD,b_attack as A
from b_attack import *
mgd,fnd=BD.mg,BD.fn;importlib.reload(A);mga,fna,dima=A.mgrid,A.fun,A.dim
BF.mg=lambda b,N:mgd(b,N) if b in('deep','ramp') else mga(b,N);BF.fn=lambda b,c,x:tuple(np.asarray(q) for q in (fnd(b,c,x) if b in('deep','ramp') else fna(b,c,x)))
D={'deep':24,'ramp':11,'logp':9,'log':24}
def job(a):
    b,f,sd=a;QC=1e9;g=np.random.default_rng(sd+5);n0=241 if b in('deep','ramp') else 161
    def F(c):
        nonlocal QC
        try:
            q=BF.val(c,b,f,n0)
            if q<QC: q=max(q,BF.val(c,b,f,n0*3//2//2*2+1));QC=min(QC,q)
        except Exception: return 1e3
        return q if np.isfinite(q) else 1e3
    w={'deep':'deep_G_0.6_0','logp':'logp_G_0.8_0','log':'log_G_0.8_0'}.get(b);c0=np.load('best/%s.npy'%w) if sd==0 and w else g.normal(size=D[b])
    c,y=cma(F,c0,.4 if sd else .15,260,14,sd);np.save('best/far2_%s_%g_%d.npy'%a,c);o=[]
    for N in (241,481,961):
        try:o.append(BF.val(c,b,f,N,1))
        except Exception:o.append((np.nan,)*4)
    return a,y,o
if __name__=='__main__':
    P='b_far2.csv';done={l.split('|')[0] for l in open(P)} if os.path.exists(P) else set();J=[(b,f,s) for s in (0,1) for f in (.7,.95,.999) for b in ('deep','logp','log','ramp')];J=[a for a in J if '%s,%g,%d'%a not in done]
    with get_context('spawn').Pool(6) as p,open(P,'a') as fh:
        for a,y,o in p.imap_unordered(job,J): fh.write('%s,%g,%d|%.4g|'%(*a,y)+' ; '.join('%.4g @(%.3g,%.3g) H %.3g'%q if isinstance(q,tuple) else str(q) for q in o)+'\n');fh.flush()
