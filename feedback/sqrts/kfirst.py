"""First cone, (V): is there k(a)>=0 with M(alpha;a,k) psd for all alpha in (0,a)? variables (b,beta,rho)."""
import numpy as np
def M(al,a,k):
    A,E=np.exp(al),np.exp(a);o=np.zeros((3,3))
    def add(c,u,w): o[:]+=c*(np.outer(u,w)+np.outer(w,u))/2
    b,B,r=np.eye(3)
    add(E/(2*(a-al)),b-B,b-B);add((E-A)/(2*al),B,B);add(E,b,b);add(-E,r,b);add(E/2,r,r);add(-A,B,B);add(A,r,B);add(-A/2,r,r)
    add(k,E*b-(E-1)*r,A*B-(A-1)*r);return o
for a in (.1,.5,1,1.5,2,3,5,8,12):
    al=a*np.r_[1e-4,1e-3,np.linspace(.01,.99,60),.999,.9999];f=lambda k:min(np.linalg.eigvalsh((lambda m:m/np.trace(m))(M(x,a,k)))[0] for x in al)
    ks=np.r_[0,np.geomspace(1e-7,3,120)];q=[f(k) for k in ks];g=[k for k,x in zip(ks,q) if x>-1e-9];print(a,'k range',(g[0],g[-1]) if g else None,'best',max(q),ks[int(np.argmax(q))],'  k*(e^a-1)',[round(float(x*np.expm1(a)),3) for x in ((g[0],g[-1]) if g else ())])
