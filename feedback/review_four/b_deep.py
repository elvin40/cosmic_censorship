"""b_attack objectives on data that vary over up to ten decades of r (large flux L0, small mu). modes G, r, E, C. b_deep.csv"""
import b_attack as A,sys,os,numpy as np;from b_attack import *
A.GENS=220
def mg(b,N): return sinhgrid(1.,N,0.,1e-11,.9)
def fn(b,c,x):
    if b=='deep': B=np.array([np.tanh(np.log((x+1e-13)/c0)/1.2) for c0 in np.geomspace(1e-9,.95,n)])
    else:
        # one log ramp with free ends + pulses at three far radii (the class of ATOMS 3.2)
        l=np.log(x+1e-13);a,w=-14+7*np.tanh(c[0]/2),1.;p=.5*np.logaddexp(l*2,2*(-19+4*np.tanh(c[1]/2)))-.5*np.logaddexp(2*l,2*(-5+4*np.tanh(c[2]/2)));q=[np.exp(-((x-e)/s)**2) for e,s in ((.3,.05),(.6,.05),(.85,.05))]
        p=p+np.gradient(p,l);return c[3]*p+sum(y*z for y,z in zip(c[4:7],q)),c[7]*p+sum(y*z for y,z in zip(c[8:11],q))
    return c[:n]@B,c[n:]@B
A.mgrid=mg;A.fun=fn;A.dim=lambda b:24 if b=='deep' else 11
def job(a):
    b,m,f,sd=a;QC=1e9;g=np.random.default_rng(sd+7);c=g.normal(size=A.dim(b))
    def F(c):
        nonlocal QC
        try:
            q=A.val(c,b,m,f,241)
            if q<QC: q=max(q,A.val(c,b,m,f,361));QC=min(QC,q)
        except Exception: return 1e3
        return q if np.isfinite(q) else 1e3
    c,y=cma(F,c,.4,A.GENS,14,sd);np.save('best/%s_%s_%g_%d.npy'%a,c);o=[]
    for N in (481,961,1441):
        try:o.append(A.val(c,b,m,f,N,1))
        except Exception as e:o.append((np.nan,)*3)
    return a,y,o
if __name__=='__main__':
    os.makedirs('best',exist_ok=True);F='b_deep.csv';done={l.split('|')[0] for l in open(F)} if os.path.exists(F) else set()
    J=[(b,m,f,s) for s in range(3) for m in 'GrEC' for f in (.2,.6,.95) for b in ('deep','ramp')];J=[a for a in J if '%s,%s,%g,%d'%a not in done]
    with get_context('spawn').Pool(4) as P,open(F,'a') as fh:
        for a,y,o in P.imap_unordered(job,J): fh.write('%s,%s,%g,%d|%.4g|'%(*a,y)+' ; '.join('%.4g @(%.3g,%.3g)'%q for q in o)+'\n');fh.flush()
