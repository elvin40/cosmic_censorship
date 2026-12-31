"""Scale-invariant limit x->inf of R4 (fields that vary only near the last ray), same discretization, leading terms only; norm int int a_f a_h max."""
from q4min import *
def setupL(X0,X1,n):
    x=np.geomspace(X0,X1,n);d=np.diff(x);xm=np.sqrt(x[1:]*x[:-1]);D=(np.eye(n)[1:]-np.eye(n)[:-1])/d[:,None];M=(np.eye(n)[1:]+np.eye(n)[:-1])/2
    e=np.zeros(n);e[-1]=x[-1];G=np.zeros((n-1,n,n));P=np.array([np.outer(m,m) for m in M]);Cz=np.zeros((n-1,n-1));Ca=np.zeros((n-1,n-1))
    # exact integrals of the coefficients on cells for z (z^2 ~ mid value)
    for j in range(n-1):
        t=xm[j];lo,hi=x[:-1],x[1:];p=lambda s:s**2/2-s**3/t;q=lambda s:-s**2/2
        cz=np.where(hi<=t,p(hi)-p(lo),q(hi)-q(lo));cz[j]=p(t)-p(x[j])+q(x[j+1])-q(t)
        mx=np.maximum(xm,t);ca=mx/2+xm**2/mx-xm
        G[j]=np.outer(e,e)+(D.T*(ca*xm**2*d))@D+(M.T*cz)@M;G[j][0,0]+=p(X0)
    A=np.array([xm[j]**2*d[j]*np.outer(D[j],D[j]) for j in range(n-1)]);W=lambda z:xm**2*(D@z)**2*d
    return x,xm,d,G,A,W,D
def alt(S,seeds,norm,its=80):
    x,xm,d,G,A,W,D=S;n=len(x);best=(9,)
    for seed in seeds:
        g=np.random.default_rng(seed);w=np.exp(-np.log(x)**2/4)*(1+.5*g.normal())+.2*np.cumsum(g.normal(size=n))/n**.5*np.minimum(1,1/x)
        for it in range(its):
            ah=W(w);Mf=np.tensordot(ah,G,1)+np.tensordot(np.einsum('jab,a,b->j',G,w,w),A,1);Nf=np.tensordot(norm@ah,A,1)
            s,Q=np.linalg.eigh(Nf);ok=s>1e-11*s[-1];Q=Q[:,ok]/np.sqrt(s[ok]);e,U=np.linalg.eigh(Q.T@Mf@Q);w0=w;w=Q@U[:,0];w/=np.sqrt(W(w).sum())
        if e[0]<best[0]: best=(e[0],w0,w)
    return best
if __name__=='__main__':
    for X,n in ((30,80),(30,160),(30,320),(300,160),(300,320),(3000,320)):
        S=setupL(1/X,X,n);x,xm=S[:2];b=alt(S,range(3),np.maximum.outer(xm,xm));W=S[5]
        print(X,n,'min %.6f'%b[0],[[float('%.3g'%xm[np.searchsorted(np.cumsum(W(z))/W(z).sum(),p)]) for p in (.05,.5,.95)] for z in b[1:]],'corr',float(abs(b[1]@b[2])/np.linalg.norm(b[1])/np.linalg.norm(b[2])),flush=True)
        np.save('lim_%d_%d.npy'%(X,n),np.array([x,b[1],b[2]]))
