# both null expansions negative (trapped) for all angles al in [0,pi] and on the closing discs; scan 0<=c<c*(eps)
import numpy as np, sys, json, os, warnings; warnings.filterwarnings('ignore')
import trap
from trap import *
def cstar(e): return (e if e>=.5 else e*e+.25)/np.sqrt(1+e*e)
def values_n(p,ep,cc,g):   # bounded normalisation: theta relative to |terms|
    A,Q,h4,h2=split(p,ep,cc); X1,al1,X2=g; o=[]
    for X,al,r0 in ((X1,al1,0.),(X2,np.zeros(len(X2)),1.),(X2,np.full(len(X2),np.pi),1.)):
        t1,t2,nr,sl,ta,aa=expansions(X,al,r0,A,h4,h2,Q,ep,cc); s=np.where(sl>0,1.,0)
        o.append((np.where(sl>0,2.,t1/nr),np.where(sl>0,2.,t2/nr)))
    return o
trap.values=values_n
if __name__=='__main__':
    fn='trap_scan_'+'_'.join(sys.argv[1:])+'.json'; res=json.load(open(fn)) if os.path.exists(fn) else {}
    for ep in [float(v) for v in sys.argv[1:]]:
        p=None
        for f in (0,.05,.2,.4,.56,.75,.9,.97) if ep!=2 else (0,.05,.2,.4,.5/cstar(2),.75,.9,.97):
            key=f"{ep},{f}"; cc=f*cstar(ep)
            if ep==0 and f>.99: continue
            if key in res: p=np.array(res[key]['p']); continue
            b=search(ep,cc,p,both=True,it=2500); fine=cost(b[1],ep,cc,grids(81,90,60),True)
            if fine<0: p=b[1]
            res[key]=dict(eps=ep,c=cc,k=cones(ep,cc)[0],worst_coarse=b[0],worst_fine=fine,p=b[1].tolist()); json.dump(res,open(fn,'w'),indent=1)
            print(ep,round(cc,4),'k',round(cones(ep,cc)[0],4),'coarse',round(b[0],4),'fine',round(fine,4),flush=True)
