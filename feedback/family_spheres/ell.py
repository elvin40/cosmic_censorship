"""Explicit elliptic tube: Q=R(-eta)C symmetric, q=(x^T Q x)^2.  Check G2=(1-k)/2 |grad q|^2/p, and the discriminant margin."""
from hom import *
def pell(h):
    a=h.tr/2; ant=(h.C[1,0]-h.C[0,1])/2; et=np.arctan2(ant,a); R=np.array([[np.cos(et),np.sin(et)],[-np.sin(et),np.cos(et)]]); Q=R@h.C
    return 4*(h.e*(Q@h.e)).sum(0)*(h.C@h.e*(Q@h.e)).sum(0),Q
if __name__=='__main__':
  for ep in (0,.2,.4,.5,.7,1,2,5,20):
    kmin=np.sqrt(max(0,(1-4*ep*ep)/2)); o=[]
    for f in (.99,.95,.8,.6,.4,.2,.05,0):
        k=kmin+f*(1-kmin); h=Hom(ep,k); p,Q=pell(h); g0,g1,g2,q=h.G(p); chk=np.abs(g2-(1-k)/2*(h.grad(q,4)**2).sum(0)/p).max()/abs(g2).max()
        r=g1/(2*np.sqrt(np.abs(g0*g2))); o.append((round(f,2),'G0min',round(g0.min()/g0.max(),2),'r',round(r.min(),2),round(r.max(),2)))
        if chk>1e-9: print('bad',chk)
    print(ep,*o,sep='\n   ')
