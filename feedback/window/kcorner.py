"""K(v;s) on lines at and beside each corner found by fold.py: s=s*(1-10^-x), x=0.02..6 step .06 and 100 equal steps in s^2. Rays with K>=0.02, arrived at all neighbors.
rho_min=min of (dK/dlog s)/(2(e^K-1)) by finite differences (exact finite form: d log(1-e^-K)/dlog s /2); conv_min=min of second divided difference of K in s^2 times s*^4/K (>=0 for convex K), only for 1-s/s*>=1e-4.
Output kcorner.csv (skip-if-done). Usage: kcorner.py nproc"""
import os,sys,csv,json,glob,numpy as np
from multiprocessing import get_context
import fold
def job(z):
    st,nm,al,off,N=z;R,f1,f2=fold.sets(st)[nm];P=fold.Plane(R,f1,f2,N);a=al+off;s,vc=P.thr(a,1.,1e-13);h=P.h(a)
    S=s*np.unique(np.r_[1-10.**-np.arange(.02,6.01,.06),np.sqrt(np.arange(1,100)/100)]);K=np.array([P.run(x*h)[2] for x in S]);K[:,:N//25]=np.nan
    with np.errstate(all='ignore'):
        W=np.log(-np.expm1(-K));d=(W[1:]-W[:-1])/np.log(S[1:]/S[:-1])[:,None]/2;d[~(K[:-1]>=.02)]=np.nan
        q=S*S;D=np.diff(K,axis=0)/np.diff(q)[:,None];C=np.diff(D,axis=0)/(q[2:]-q[:-2])[:,None]*s**4/K[1:-1];C[~(K[1:-1]>=.02)]=np.nan
        E=np.diff(np.expm1(K),axis=0)/np.diff(q)[:,None];mono=np.nanmin(np.diff(K,axis=0))
    C[1-S[1:-1]/s<1e-4]=np.nan                 # closer to s* the second difference is rounding noise
    i=np.unravel_index(np.nanargmin(d),d.shape);j=np.unravel_index(np.nanargmin(C),C.shape)
    return [st,nm,al,off,N,'%.6f'%s,'%.4f'%vc,'Kmax %.2f'%np.nanmax(K),'min dK %.1e'%mono,'rho_min %.5f at 1-s/s*=%.1e v=%.3f K=%.3f'%(d[i],1-S[i[0]]/s,P.v[i[1]],K[i]),'conv_min %.4f at 1-s/s*=%.1e v=%.3f K=%.3f'%(C[j],1-S[j[0]+1]/s,P.v[j[1]],K[j[0]+1,j[1]])]
if __name__=='__main__':
    J=[]
    for F in sorted(glob.glob('out/*_400.json')):
        d=json.load(open(F));st=d['name'].split('_')[0];st='two' if st=='in' else st;c=d['corners']
        if c: k=max(c,key=lambda k:abs(k['v'][0]-k['v'][1]));J+=[(st,d['name'],k['al'],o,N) for o in(0.,-1e-3,1e-3,-3e-2,3e-2) for N in(400,800)]
        J+=[(st,d['name'],d['at'],0.,N) for N in (400,800)]
    F='kcorner.csv';done={(l[1],float(l[2]),float(l[3]),int(l[4])) for l in csv.reader(open(F))} if os.path.exists(F) else set();J=[z for z in J if z[1:] not in done]
    if len(sys.argv)>2: J=J[:int(sys.argv[2])]
    with get_context('fork').Pool(int(sys.argv[1])) as p,open(F,'a',newline='') as fh:
        for o in p.imap_unordered(job,J): csv.writer(fh).writerow(o);fh.flush();print(*o,flush=True)
