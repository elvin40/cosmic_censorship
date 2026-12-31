"""u* and A of the first threshold on a grid of directions (i,j). args: i0 i1 ni j0 j1 nj N file.csv ; skip-if-done"""
from ev2 import *; import csv,os
from multiprocessing import get_context
def J(a):
    i,j,N=a; q=crit(pt(i,j),N,A0=2.2,fac=1.01)
    if q is None: return [i,j,N]
    H=q['b'][3]; H=H[H[:,0]<q['us']-1e-14]; return [i,j,N,float(q['lo']),float(q['us']),float(q['v']),show(q)]
if __name__=='__main__':
    i0,i1,ni,j0,j1,nj,N,f=sys.argv[1:9]; done={(round(float(l[0]),12),round(float(l[1]),12),int(l[2])) for l in csv.reader(open(f))} if os.path.exists(f) else set()
    L=[(float(i),float(j),int(N)) for j in np.linspace(float(j0),float(j1),int(nj)) for i in np.linspace(float(i0),float(i1),int(ni))]; L=[a for a in L if (round(a[0],12),round(a[1],12),a[2]) not in done]
    with get_context('fork').Pool(8) as P,open(f,'a',newline='') as fh:
        W=csv.writer(fh)
        for r in P.imap_unordered(J,L): W.writerow(r);fh.flush()
