"""Reconstruct the measure mu in w/sigma = int e^{sigma l} dmu(l) from exact Taylor coefficients (polynomial data):
moments m_k = k! c_{k+1}. Gauss nodes/weights (n nodes from 2n moments) show where mu lives. Uses posrep/exactser.py (exact rationals) and mpmath."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/posrep')
from exactser import *
import mpmath as mp
mp.mp.dps=80
def gauss(m):
    n=len(m)//2;H=mp.matrix(n,n);b=mp.matrix(n,1)
    for i in range(n):
        b[i]=-m[i+n]
        for j in range(n): H[i,j]=m[i+j]
    a=mp.lu_solve(H,b);roots=mp.polyroots([mp.mpf(1)]+[a[n-1-i] for i in range(n)],maxsteps=400,extraprec=400)
    V=mp.matrix(n,n);r=mp.matrix(n,1)
    for i in range(n):
        r[i]=m[i]
        for j in range(n): V[i,j]=roots[j]**i
    w=mp.lu_solve(V,r);return roots,w
v=Y+X
for name,h,n in (('h=v',v,12),('h=v^2',v**2,10),('h=1-(1-v)^3',1-(1-v)**3,8)):
    c=coeffs(h,n)
    for (y,vv) in ((fmpq(1,1000),1),(fmpq(1,2),1),(1,1)):
        q=ev(c,y,vv);m=[mp.mpf(int((fact(k)*z).p))/mp.mpf(int((fact(k)*z).q)) for k,z in enumerate(q)]
        roots,w=gauss(m)
        ok=all(abs(mp.im(z))<mp.mpf(10)**-30 for z in roots)
        print('%-12s label (%s,%s): nodes real: %s' %(name,y,vv,ok))
        print('   nodes  :',' '.join(mp.nstr(mp.re(z),6) for z in sorted(roots,key=lambda z:mp.re(z))))
        print('   weights:',' '.join(mp.nstr(mp.re(w[i]),4) for i in sorted(range(len(roots)),key=lambda i:mp.re(roots[i]))))
        print('   ratio of last moments m_k/(k m_{k-1}): %s  (-> 1/sigma* if mu has an exponential tail)'%mp.nstr(m[-1]/(len(m)-1)/m[-2],6),flush=True)
