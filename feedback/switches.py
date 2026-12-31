"""Leading rates of the half-echo map with single terms of the linearized equation switched off. eps = (ray shift, local blueshift, mass response). Run from delay_direction/."""
import sys
sys.path.insert(0,'.')
from spectrum import *
tag=sys.argv[1];B,S=bgrun(tag,128)
for M in (64,96):
    for name,eps in (('full',(1,1,1)),('no ray shift',(0,1,1)),('no local blueshift',(1,0,1)),('no mass response',(1,1,0)),('ray shift only',(1,0,0)),('local only',(0,1,0)),('mass response only',(0,0,1)),('none (pure transport)',(0,0,0))):
        P,C,h,R,u,Tb=hmap(B,S,5.0,M,eps=eps);w,V=np.linalg.eig(P);o=np.argsort(-abs(w));w,V=w[o],V[:,o];c=np.abs(C.o.C@V);hi=(c[M//2:]**2).sum(0)/(c**2).sum(0)
        good=[(np.log(abs(w[j]))/HE,w[j]) for j in range(12) if hi[j]<1e-3][:4]
        print(M,'%-22s'%name,'resolved rates:',' '.join('%.3f%s'%(r,'' if abs(z.imag)<1e-9 else '(c)') for r,z in good),flush=True)
