"""Claim 5 without polynomials: data = all piecewise-linear functions on N rays (review_cone/rcommon.rays, ray flow written for an earlier report). Norm int (1-x) omega f_x^2 modulo translation; f_x is constant on each cell."""
from rs import *; import importlib; rc=importlib.import_module('sys'); sys.path.insert(0,H+'/../review_cone')
from rcommon import rays
X0=np.linspace(0,1,200001); C0=np.r_[0,np.cumsum((lambda v:(v[1:]+v[:-1])/2*np.diff(X0))((1-X0)*omega(np.minimum(X0,1-1e-15))))]
def rows(x,F): d=np.diff(x); w=np.diff(np.interp(x,X0,C0)); return np.sqrt(w)[:,None]/d[:,None]*np.diff(F,axis=0)     # cell weight = exact integral
def raysetup(B,S,T,N,M=96):
    K=dict(zip(('P','C','h','R','u','T'),hmap(B,S,T,M))); K['o']=o=K['C'].o; h0=K['h']; h1=-state(B,S,K['T']+HE,M)[1]; X,x,Pr,lo=rays(K,B,N)
    e0,e1=(lambda f:o.ev(f,X)[:,None]),(lambda f:o.ev(f,x)[:,None]); S0=rows(X,np.eye(N)); S1=rows(x,Pr); u0=e0(hu_(o,h0)); q0=S0@u0; q0/=np.linalg.norm(q0)
    # coordinates: columns of Zs = nodal data, orthonormal, orthogonal to translation; constants dropped
    Bq=np.linalg.svd(q0.T)[2][1:].T; Zs=np.vstack([np.zeros((1,N-2)),np.cumsum((np.diff(X)/np.sqrt(np.diff(np.interp(X,X0,C0))))[:,None]*Bq,axis=0)])
    u1=rows(x,e1(hu_(o,h1))); u1/=np.linalg.norm(u1); pr=lambda F:F-u1@(u1.T@F); a=Bq.T@rows(X,e0(h0))[:,0]; a/=np.linalg.norm(a); Y=pr(S1@Zs); e=pr(rows(x,e1(h1)))[:,0]; e/=np.linalg.norm(e); return K,a,e@Y,Y
if __name__=='__main__':
    B,S=bgrun(TAGS[0],128,Tend=7.8)
    for T,cs in ((4.0,(.5,.6,.74)),(4.3,(.5,.6,.72)),(4.6,(.5,.7,.82)),(4.9,(.7,.8,.82)),(5.2,(.76,.78,.82)),(5.4,(.74,.78,.8))):
        for N in (200,400): K,a,l,Y=raysetup(B,S,T,N); print('T %.2f rays %d'%(K['T'],N),[('c=%.2f margin %+.3f'%(r[1],r[0])) for r in cone(a,l,Y,cs,np.geomspace(100,15000,24))],'singular values of P 1,2,3,10: ',np.round(np.linalg.svd(Y,compute_uv=False)[[0,1,2,9]],1),flush=True)
