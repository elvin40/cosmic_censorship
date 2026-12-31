"""Item 1: ten dispersing runs just below and ten collapsing runs just above the threshold on L1, L5, L14.
below: author's domain R0 at 2400 rays, domain 2.2 R0 at the same spacing (is there a later collapse on rays v>R0?), dn.py. above: ev.py stop at 1-1e-4, dn.py; number of rays not arrived."""
import sys,os,json,numpy as np
from multiprocessing import get_context
sys.path.insert(0,'../scan');H=os.getcwd();os.chdir('../scan');import ev,lines;os.chdir(H);import dn
C=json.load(open('../scan/changes.json'));N=2400
def one(z):
    l,e=z;R,f=lines.L[l];s=C[l]['changes'][1][1]*(1+e);r=ev.grid(R,N);a=ev.run(r,s*f(r));v=np.r_[0,r];h=s*f(np.r_[1e-9,r]);d=dn.run(v,h)
    if e<0: M=int(2.2*N);rr=np.arange(1,M+1)*R/N;b=ev.run(rr,s*f(rr));return l,e,'ev',a[0],'max mu %.4f'%a[2],'| dn',d[0],'%.4f'%d[4],'| domain 2.2R0: ev',b[0],'max mu %.4f'%b[2]
    b=ev.run(r,s*f(r),1-1e-4);return l,e,'ev',a[0],'max mu %.4f r=%.4f'%(a[2],a[3]),'rays left',a[6],'| stop 1-1e-4:',b[0],'%.6f r=%.4f'%(b[2],b[3]),'| dn',d[0],'%.4f'%d[4],'arrived',d[1]
if __name__=='__main__':
    E=[x for y in (-4,-3.6,-3.2,-2.8,-2.4,-2,-1.7,-1.4,-1.1,-.8) for x in (-10.**y,10.**y)]
    with get_context('fork').Pool(4) as p:
        for q in p.imap(one,[(l,e) for l in ('L1','L5','L14') for e in sorted(E)]): print(*q,flush=True)
