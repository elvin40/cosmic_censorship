"""Dense test of the 3 lines of bad.py: 300 logarithmic values of s/s*-1 in 1e-8..1e-4, ev.py and dn.py, 800, 1600, 3200 rays. Dispersing runs above s*: number, largest distance, range of the peak of mu."""
import csv,re,sys,numpy as np,fold
from multiprocessing import get_context
from check import EvPlane
def job(z):
    nm,off,cl,N=z;l=[r for r in csv.reader(open('check.csv')) if r[1]==nm and r[3]=='ev' and r[4]=='800'][0];t=','.join(l);a=float(re.search(r'al (\d\S+)',t).group(1))+off;R,f1,f2=fold.sets('two')[nm]
    Q=(EvPlane if cl=='ev' else fold.Plane)(R,f1,f2,N);s=Q.thr(a,float(re.search(r' s (\S+)',t).group(1)),1e-13)[0];h=Q.h(a);d=np.logspace(-8,-4,300);o=[Q.run(s*(1+x)*h) for x in d];w=[(x,q[4]) for x,q in zip(d,o) if q[0]==0]
    return nm,off,cl,N,'s* %.7f'%s,'dispersing %d'%len(w),('largest distance %.1e, peak mu %.3f to %.3f'%(max(w)[0],min(q[1] for q in w),max(q[1] for q in w)) if w else ''),'last non-finite stop at %.1e'%max([x for x,q in zip(d,o) if q[0]==9]+[0])
if __name__=='__main__':
    import check
    J=[(n,o,c,N) for N in(800,1600,3200) for n,o in L for c in('ev','dn')] if (L:=[(l.split()[0],float(re.search(r'offset (\S+)',l).group(1))) for l in open('bad.log') if 'offset' in l]) else []
    J=[(n,(1 if o>0 else -1)*10**(round(np.log10(abs(o))*2)/2),c,N) for n,o,c,N in J]
    with get_context('fork').Pool(8) as p:
        for r in p.imap(job,J): print(*r,flush=True)
