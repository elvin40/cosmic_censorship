"""Nonsmooth part at C of a march from a central field: r(y,tau)=h-series, y=1-X/X_C, on lines of decreasing max y. A field with kappa=a_mean has the nonsmooth modes y^(p+i w), p=a/(1-a), so r/y^p is bounded and its size A measures the distance to an echoing solution that is smooth at C.
usage: nonsm.py state|H:value nt oC"""
from march import *; import centerx
a=sys.argv; nt,oC=int(a[2]),int(a[3])
if a[1]=='pred5': H=float(np.load(D0+'/st/s5B.npz')['H']); c=tail(centerx.predict([D0+'/st/'+f for f in ('s2B','s3B','s4C')],H,128),60,105,200)
elif a[1].startswith('H:'): H=float(a[1][2:]); c=tail(centerx.predict([D0+'/st/'+f for f in ('s2B','s3B','s4C','s5B')],H,128),60,105,230)
else: c,H=cen(D0+'/st/'+a[1],K=128); c=tail(c,60,105,230)
cc=np.r_[c.real,-c.imag]; d=M8(len(c),nt,cfl=float(os.environ.get('CFL','.8')),oC=oC); Y,_,_,_=d.go(cc,H,1e-7)
q=d.cone(Y,H); p=q['am']/(1-q['am'])
for ym in ((.45,.35,.27,.2) if len(a)<5 else [float(v) for v in a[4].split(',')]):
    Y1,w,_,_=d.go(cc,H,ym); y=1-Y1[0]/q['XC']; S=sum(z*y**k for k,z in enumerate(q['h'])); r=Y1[1]-S; print('%s P %.6f p %.3f | max y %.3f: max|r| %.2e, max |r|/y^p %.2e, last term of the series %.1e'%(a[1],2*H,p,y.max(),abs(r).max(),(abs(r)/y**p).max(),abs(q['h'][-1]*y**oC).max()),flush=True)
