"""NUMERICAL search. Quadratic form E=int w3 F'''^2+w2 F''^2+w1 F'^2 ds on the cones u=const (|u|=1 scaling), F_uv=-(1/4)(L+kap*mh)/R^2 F.
z=(F/s^3,F'/s^2,F''/s,F'''). dE/dt+2 p0 E = int (1/s) z^T[s*A0+L*A1+kap*A2]z ds, plus null forms d/ds(z^T K z). Pointwise matrix inequality on a grid.
args: L0 kap [p0]"""
import guard
from base import *
try: import cvxpy as cp
except ImportError: cp=None
def qfun(sg,s,n=60):
    out=[]
    for i in (0,1):
        c=cheb((lambda s:4/back(sg,s)[0]**2) if i==0 else (lambda s:4*back(sg,s)[1]/back(sg,s)[0]**2),n); d=Ch.chebder(c)*2; e=Ch.chebder(d)*2; y=2*s-1; q,q1,q2=[Ch.chebval(y,k) for k in (c,d,e)]
        out.append((q,s*q1-2*q,s*s*q2-4*s*q1+6*q))
    return out
D=np.array([[-3,1,0,0],[0,-2,1,0],[0,0,-1,1]],float)      # s z' = D z
Pj=np.eye(4)[:3]
def solve(L0,kap,p0=1.63,nsg=8,ns=30,dw=8,dk=10,verb=False,full=True):
    s=(1-np.cos(np.pi*(np.arange(ns)+.5)/ns))/2; s=np.r_[s,1.]; y=2*s-1; sgs=2*np.pi*np.arange(nsg)/nsg
    w=[cp.Variable(dw+1) for _ in range(3)]; V=Ch.chebvander(y,dw); Vd=np.array([Ch.chebval(y,Ch.chebder(c)*2) if dw else 0*y for c in np.eye(dw+1)]).T
    W3,W2,W1=[V@c for c in w]; d3,d2,d1=[Vd@c for c in w]; Vk=Ch.chebvander(y,dk); Vkd=np.array([Ch.chebval(y,Ch.chebder(c)*2) for c in np.eye(dk+1)]).T
    con=[W3>=1,W2>=0,W1>=0]; th=cp.Variable()
    E=lambda i,j:(np.outer(np.eye(4)[i],np.eye(4)[j])+np.outer(np.eye(4)[j],np.eye(4)[i]))/2
    B3=[E(i,j) for i in range(3) for j in range(i,3)]
    for sg in sgs:
        (q,q1,q2),(m,m1,m2)=qfun(sg,s)
        k=[cp.Variable((dk+1,6)) for _ in range(2)]; Kv=[Vk@a for a in k]; Kd=[Vkd@a for a in k]
        for i in range(len(s)):
            si=s[i]
            Lf=lambda q,q1,q2: -.5*(W3[i]*(q[i]*E(3,2)+2*q1[i]*E(3,1)+q2[i]*E(3,0))+W2[i]*si**2*(q1[i]*E(2,0)+q[i]*E(2,1))+W1[i]*si**4*q[i]*E(1,0))
            A1=Lf(q,q1,q2); A2=Lf(m,m1,m2)
            A0=si*(((1+2*p0-6)*W3[i]-(1-si)*d3[i])*E(3,3)+si**2*((1+2*p0-4)*W2[i]-(1-si)*d2[i])*E(2,2)+si**4*((1+2*p0-2)*W1[i]-(1-si)*d1[i])*E(1,1))
            nul=lambda a:sum(si*Kd[a][i,j]*B3[j]+Kv[a][i,j]*(B3[j]@Pj.T@D+(B3[j]@Pj.T@D).T) for j in range(6))
            con+=[A0+L0*A1+kap*A2+nul(0)<<-th*np.diag([1,1,1,1])*si]
            if full: con+=[A1+nul(1)<<0*np.eye(4)]
        for a in range(2 if full else 1): con+=[sum(Kv[a][-1,j]*B3[j] for j in range(6))[:3,:3]>>0]      # boundary -zKz at s=1
    pr=cp.Problem(cp.Maximize(th),con+[th<=1e-2]); pr.solve(solver=cp.CLARABEL,verbose=verb)
    return pr.status,th.value,[c.value for c in w],s
if __name__=='__main__':
    import time
    for L0,kap in ((12,1),(12,-3),(30,-3),(110,-3)):
        t=time.time(); st,th,w,s=solve(L0,kap); print(L0,kap,st,th,'%.0fs'%(time.time()-t),[None if c is None else Ch.chebval(np.linspace(-1,1,6),c).round(2) for c in w],flush=True)
