"""Lines through zero for the counterexample class and lines2 profiles: Gs=(1-w'^2/(2ww''))/w (convexity of sqrt(1-lambda)) and (V), all labels, two grids."""
from cex import *;import lines2 as l2
for nm,p in (('P',dict(P,db=1.)),('Q',dict(Q,db=1.))):
    for N in (601,1201):
        v,vp,Ar,E,C,ok=evolve(p,N);m=meas(*fields(Ar[:,0],vp),v);print(nm,'radial',N,ok,{k:m[k] for k in('V','V1','Gs','S2','w2')},flush=True)
for k in range(6):
    for N in (301,601):
        v,vp=lin(1.,N);h=l2.prof(k)(v);h=h-h[0];s=l2.thr(v,vp,h,36)
        for f in (.3,.9,.9999):
            A,E,C,T,last,n=go(v,vp,np.array([s*f*h,s*f*h,0*v]),store=1,jump=1e9);m=meas(*fields(A[:,0],vp),v);print('line',k,N,f,last==N-1,'%.0e'%np.nanmax(C[:,8]),{q:m[q] for q in('Gs','w2')},flush=True)
