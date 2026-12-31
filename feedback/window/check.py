"""Recheck of corners found by fold.py (N=400) with two codes. For each corner: relocate it (window +-0.02 in al) with dn.py at 800, 1600 and with ev.py (author's scheme) at 800, 1600: jump of ln s*, slopes on both sides.
Then lines at al_c +- 10^-k, k=1.5..6: outcomes at s*(1+-10^-x), x=.5..7 step .25 (dn 800 and ev 800). 'bad' = lines whose outcome sequence is not dispersal then collapse.
Output check.csv (skip-if-done). Usage: check.py nproc"""
import os,sys,csv,json,glob,time,numpy as np
from multiprocessing import get_context
import fold,ev
class EvPlane(fold.Plane):
    def run(s,h):
        s.n+=1;o=ev.run(s.v[1:],h[1:],.995);N=len(s.v)-1;a=0 if o[0]==0 else 1 if o[0]==1 else 9;s.nine+=(a==9 and o[2]<.9);return a,min(N-o[6],N),None,None,o[2]
def job(z):
    st,nm,al,code,N=z;t=time.time()
    try:
        R,f1,f2=fold.sets(st)[nm];C=(fold.Plane if code=='dn' else EvPlane)(R,f1,f2,N);T={};g=None
        for a in al+np.linspace(-.02,.02,9): T[a]=C.thr(a,g if g else 1.,1e-10);g=T[a][0]
        K=fold.corners(C,T);out=[st,nm,al,code,N,'corners %d'%len(K)]
        for k in K[:2]: out.append('al %.8f width %.0e v %.2f/%.2f s %.6f jump %.1e slopes %s'%(k['al'],k['width'],*k['v'],k['s'],k['jump'],['%.4f/%.4f'%q[1:] for q in k['slopes']]))
        if N==800 and K:
            bad=0;n=0;X=np.arange(.5,7.01,.25)
            for sg in (-1,1):
                for e in np.arange(1.5,6.1,.5):
                    a=K[0]['al']+sg*10**-e;s=C.thr(a,K[0]['s'],1e-12)[0];y=np.r_[s*(1-10**-X),s*(1+10**-X[::-1])];c=[C.run(x*C.h(a))[0]!=0 for x in y];n+=1;bad+=sum(p!=q for p,q in zip(c,c[1:]))!=1
            out.append('lines %d bad %d'%(n,bad))
        return out+['%.0fs'%(time.time()-t)]
    except Exception as e: import traceback; return [st,nm,al,code,N,'ERROR '+traceback.format_exc()[-300:]]
if __name__=='__main__':
    J=[]
    for F in sorted(glob.glob('out/*_400.json')):
        d=json.load(open(F));st=d['name'].split('_')[0];st='two' if st=='in' else st
        c=[k for k in d['corners']]
        if c: k=max(c,key=lambda k:abs(k['v'][0]-k['v'][1]));J+=[(st,d['name'],k['al'],m,N) for m,N in (('dn',800),('ev',800),('dn',1600),('ev',1600))]
    F='check.csv';done={(l[1],l[3],int(l[4])) for l in csv.reader(open(F))} if os.path.exists(F) else set();J=[z for z in J if (z[1],z[3],z[4]) not in done]
    if len(sys.argv)>2: J=J[:int(sys.argv[2])]
    J.sort(key=lambda z:z[4])
    with get_context('fork').Pool(int(sys.argv[1])) as p,open(F,'a',newline='') as fh:
        for o in p.imap_unordered(job,J): csv.writer(fh).writerow(o);fh.flush();print(*o,flush=True)
