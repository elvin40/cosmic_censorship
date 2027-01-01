"""the slices of instant.py as a function (same formulas)"""
from flow import *
_b={}
def F0(P,g,s): A,u,c=P[:3]; M=np.outer(u,c); return M+M.T-2*g*A-2*s*np.outer(u,u)+2*s*g*np.eye(len(u))
def slices(nm,N,nt,q):
    b=_b.setdefault((nm,N),None) or Flow(nm,N,e1=.02); _b[nm,N]=b; n1=slice(1,N-1); out=[]
    for i in range(nt):
        f=b.bg(i/nt); x,B,a=(f[k][n1] for k in ('x','B','a')); X=x/f['rc']/q[2]; D0=(q[0]-q[1])/(1+X*X); w=x**q[1]*(X*X/(1+X*X))**((q[0]-q[1])/2)*(1-x)**q[3]; wt=-f['rcd']/f['rc']*D0; wx=(D0+q[1])/x-q[3]/(1-x)
        j=1.5*a*B/x-.5+.5*(wt-(B-x)*wx); r=np.sqrt(np.maximum((b.C[-1]*f['xs'])[n1]*w,1e-300)); Kf=b.K(f); K=Kf[n1,n1]*r[:,None]/r; A=(K+K.T)/2; A[np.arange(N-2),np.arange(N-2)]+=j; Z=f['hx']; S=(Kf@Z)[n1]-B/x**2*f['th'][n1]*((1+a)*f['th'][n1]**2-3*a); e=r*f['Vx'][n1]; e/=np.linalg.norm(e)
        Q=np.linalg.qr(np.c_[e,np.eye(N-2)[:,1:]])[0][:,1:]; A=Q.T@A@Q; z=Q.T@(r*Z[n1]); nz=np.linalg.norm(z); u=z/nz; s=Q.T@(r*S)/nz; Au=A@u; out.append((A,u,2*Au-s-u*(u@Au)+u*(s@u),b.H/nt))
    return out
