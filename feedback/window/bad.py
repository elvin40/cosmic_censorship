"""The 3 lines of check.csv (ev.py, 800 rays) with more than one change of outcome: same lines with ev.py at 800, 1600, 3200 and dn.py at 800, 1600, 3200; lists every change, its distance to s*, and the peak of mu there."""
import csv,json,re,numpy as np,fold
from check import EvPlane
X=np.arange(.5,7.01,.25);tot=0
for nm in ('two_5_0.15','two_6.5_0.6','two_6.5_0.15'):
    l=[r for r in csv.reader(open('check.csv')) if r[1]==nm and r[3]=='ev' and r[4]=='800'][0];al=float(re.search(r'al (\S+)',','.join(l)).group(1));sc=float(re.search(r' s (\S+)',','.join(l)).group(1));R,f1,f2=fold.sets('two')[nm]
    P=EvPlane(R,f1,f2,800);found=[]
    for sg in(-1,1):
        for e in np.arange(1.5,6.1,.5):
            a=al+sg*10**-e;s=P.thr(a,sc,1e-12)[0];x=np.r_[-10**-X,10**-X[::-1]];o=[P.run(s*(1+d)*P.h(a)) for d in x];c=[q[0]!=0 for q in o]
            if sum(p!=q for p,q in zip(c,c[1:]))!=1: found.append(a);print(nm,'ev 800 al',a,'offset %+.0e'%(sg*10**-e),'s*',s,[('%+.2e'%d,q[0],round(q[4],3)) for d,q in zip(x,o)][20:36],flush=True)
    for a in found:
        for cl,n in ((EvPlane,'ev'),(fold.Plane,'dn')):
            for N in (800,1600,3200):
                Q=cl(R,f1,f2,N);s=Q.thr(a,sc,1e-13)[0];h=Q.h(a);d=np.r_[-10**-np.arange(1,9.01,.1),10**-np.arange(9,.99,-.1)];o=[Q.run(s*(1+t)*h) for t in d];c=[q[0]!=0 for q in o];ch=['%+.1e -> %+.1e'%(d[i],d[i+1]) for i in range(len(d)-1) if c[i]!=c[i+1]];print('  ',n,N,'s* %.9f'%s,'changes',len(ch),ch[:8],flush=True)
