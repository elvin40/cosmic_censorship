"""Orthonormal coordinates for Q(p)=<u,p>^2-gamma<p,p> modulo V_x, u=h_x normalized, <,> with weight w; largest exit gamma for a given entry gamma of an operator."""
from qp import *
def wt(b,f,q,be=1.):
    """w=x-independent form in X=x/rho_c: X^a1 (X^2/(1+X^2))^((a0-a1)/2) (1-x)^be ; returned on all nodes (0 at x=0)"""
    a0,a1,g=q[:3]; X=b.x/f['rc']/g; w=np.zeros(b.N); X=X[1:]; w[1:]=np.exp(a1*np.log(X)+(a0-a1)/2*np.log(X*X/(1+X*X)))*np.maximum(1-b.x[1:],0)**be*((1/(1+X*X)+1/q[3]**2) if len(q)>3 else 1.); return w     # q[3]=X0: additional factor 1/(1+X^2)+1/X0^2
class Fr:
    """frame at node k: r=sqrt(quad*w), projection off V_x, axis"""
    def __init__(s,R,k,q,be=1.,f=None):
        b=R.b; f=s.f=f or R.f(k); s.w=wt(b,f,q,be); s.r=np.sqrt(b.Q*s.w); e=s.r*f['Vx']; s.e=e/np.linalg.norm(e); u=s.pr(s.r*f['hx']); s.nh=np.linalg.norm(u); s.u=u/s.nh
    def pr(s,Y): return Y-np.outer(s.e,s.e@Y) if Y.ndim>1 else Y-s.e*(s.e@Y)
def data(R,F,m,e=None):
    """orthonormal data (columns q) and their node values"""
    b=R.b; Bs=splines(b,m,e or 2*F.f['rc']); Z=F.pr(F.r[:,None]*Bs); U,s,Vt=np.linalg.svd(Z,full_matrices=False); k=s>1e-7*s[0]; return U[:,k],Bs@(Vt[k].T/s[k])
def pieces(R,F,F1,S,m,u=None,u1=None):
    """s2,a,c for nxt: S^TS eigen, S^T u', u in its eigenbasis; also matrices"""
    q,T=data(R,F,m); S1=F1.pr(F1.r[:,None]*(S@T)); s2,U=np.linalg.eigh(S1.T@S1); s2=np.maximum(s2,1e-300); return s2,U.T@(S1.T@(F1.u if u1 is None else u1)),U.T@(q.T@(F.u if u is None else u))
def nxt(s2,a,c,gam):
    """max over mu of the largest log gamma' with (a.p)^2-gamma' p.s2 p - mu((c.p)^2-gam|p|^2)>=0"""
    lt=np.log(a@a)
    def ok(y,l):
        mu=np.exp(l); a1=a/np.exp(l/2); d=gam-np.exp(y)*s2/mu; n=(d<0).sum()
        if n>1: return False
        G11=1+(a1*a1/d).sum(); G22=-1+(c*c/d).sum(); G12=(a1*c/d).sum(); dt=G11*G22-G12**2; return (n==0 and dt<0) or (n==1 and dt>0 and G11<0)
    def top(L):
        out=[]
        for l in L:
            lo,hi=-14.,.01
            if not ok(lo,l): out.append(-99.); continue
            for _ in range(24):
                m=(lo+hi)/2
                if ok(m,l): lo=m
                else: hi=m
            out.append(lo)
        return np.array(out)
    L=np.linspace(np.log(s2[-1])-18,np.log(s2[-1])+3,43)
    for _ in range(3): v=top(L); k=int(v.argmax()); L=np.linspace(L[max(k-1,0)],L[min(k+1,len(L)-1)],9)
    v=top(L); k=int(v.argmax()); return v[k],L[k]
GS=np.r_[.02,.04,.07,.1,.15,.2,.3,.4,.5,.6,.7,.8,.9]
def curve(P): return np.array([nxt(*P,g) for g in GS])
def loop(P,Lp):
    """best log(gamma returned/gamma) for the composition exit->(plateau Lp)->entry->(passage P)->exit"""
    best=(-99,)
    for g in GS:
        y,l=nxt(*Lp,g)
        if y<-13: continue
        z,l2=nxt(*P,np.exp(y)); best=max(best,(z-np.log(g),g,np.exp(y),np.exp(z),(l+l2)/2))
    return best
if __name__=='__main__':
    q=(2.,-2.,1.)
    for nm in sys.argv[1:]:
        R=Run(nm,48)
        for te,tx in ((-.5,.75),(-1.,.75),(-1.5,.75),(-1.,.5)):
            i,j=R.node(te),R.node(tx); Sp=R.map(i,j); Sl=R.map(j,i+48); Fe,Fx=Fr(R,i,q),Fr(R,j,q); P=pieces(R,Fe,Fx,Sp,70); L=pieces(R,Fx,Fe,Sl,70); c=curve(P); d=curve(L); w=loop(P,L)
            print('%s entry %+.2f exit %+.2f'%(nm,R.tau[i],R.tau[j]),'| passage: exit c2 for entry c2 =',' '.join('%.2f>%s'%(g,'%.3f'%np.exp(y) if y>-13 else '-') for g,y in zip(GS,c[:,0])),'| rest:',' '.join('%.2f>%s'%(g,'%.3f'%np.exp(y) if y>-13 else '-') for g,y in zip(GS,d[:,0])),'| loop gain %.2f'%w[0],np.round(w[1:],3),flush=True)
