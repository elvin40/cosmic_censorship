"""Continuation of trapped spheres in (eps, f=c/c*(eps)); start: (2,0.5). Usage: chain.py tag eps:f eps:f ..."""
from search2 import *
tag=sys.argv[1]; fn=f'chain_{tag}.json'; res=json.load(open(fn)) if os.path.exists(fn) else {}
d=np.array([-4.2,.045,-.013,-.041,-.307,-.031,-.236,-.054,-.06,-.291,.07]); last=(2.,.55)
for a in sys.argv[2:]:
    if a[0]=='@': d=np.array(res[a[1:]]['d']); continue
    ep,f=map(float,a.split(':')); cc=f*cstar(ep)
    if a not in res:
        both=True; r=fit(d+np.r_[0,0,0,gauge(ep,cc),0,0,0],ep,cc,True,Ts=(15,60,250)); fine=cost(r[1],ep,cc,grids(161,180,100),True)
        if fine>=0:
            both=False; r=fit(d+np.r_[0,0,0,gauge(ep,cc),0,0,0],ep,cc,False,Ts=(15,60,250)); fine=cost(r[1],ep,cc,grids(161,180,100),False)
        res[a]=dict(eps=ep,c=cc,k=cones(ep,cc)[0],both=both,fine=fine,p=r[1].tolist(),d=(r[1]-np.r_[0,0,0,gauge(ep,cc),0,0,0]).tolist()); json.dump(res,open(fn,'w'),indent=1)
        print(a,'c',round(cc,4),'k',round(cones(ep,cc)[0],3),'trapped' if both else 'outer only','coarse',round(r[0],4),'fine',round(fine,4),flush=True)
    if res[a]['fine']<0: d=np.array(res[a]['d'])
