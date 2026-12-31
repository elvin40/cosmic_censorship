import sys
sys.path.insert(0,'.')
from spectrum import *
tag=sys.argv[1];B,S=bgrun(tag,128)
for M in [int(a) for a in sys.argv[2:]]:
    P,C,h,R,u,Tb=hmap(B,S,5.0,M);w,V=np.linalg.eig(P);o=np.argsort(-abs(w));w,V=w[o],V[:,o]
    i=next(j for j in range(2,9) if abs(w[j].imag)>1e-6);x=C.o.x
    for nm,j in (('pair',i),('growing',0),('time shift',1)):
        v=V[:,j];a=np.abs(v);c=np.abs(C.o.C@v);k=np.arange(M)
        print(M,nm,'peak at x=%.3f; |v| at x=0: %.2f of max; fraction of Chebyshev weight in top half of modes %.1e, top quarter %.1e; mean mode index %.1f'%(x[a.argmax()],a[0]/a.max(),(c[M//2:]**2).sum()/(c**2).sum(),(c[3*M//4:]**2).sum()/(c**2).sum(),(k*c**2).sum()/(c**2).sum()))
