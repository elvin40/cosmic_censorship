"""Minimize the quartic one-cone rate R4(f,h) over both fields (alternation). z=-(phi-phi(b)), x=r/(b-r), a=x^2 z'^2, m=xz.
R4=int a_h G_f + int a_f G_h, G_f(tau)=u^2+int[s1+(1+x)^2/max-x]a+int_0^tau(x-3x^2/tau-2x/tau)z^2-int_tau^inf x z^2-2 int_tau^inf s^-2 z y, s1=(3+max)/2"""
import numpy as np,sys
def setup(X0,X1,n):
    x=np.geomspace(X0,X1,n);d=np.diff(x);xm=np.sqrt(x[1:]*x[:-1]);D=(np.eye(n)[1:]-np.eye(n)[:-1])/d[:,None];M=(np.eye(n)[1:]+np.eye(n)[:-1])/2
    # y at midpoints: int_0^x s z ; z const below X0
    cell=(xm*d)[:,None]*M;Y=np.zeros((n-1,n));Y[:,0]+=X0**2/2;Y+=np.cumsum(cell,0)-cell/2
    ZY=[(M[j][:,None]*Y[j][None]+Y[j][:,None]*M[j][None]) for j in range(n-1)]
    G=np.zeros((n-1,n,n));tail=np.zeros((n,n));T=[None]*(n-1)
    e=np.zeros(n);e[-1]=x[-1]
    for j in range(n-2,-1,-1):
        tail_half=tail+.5*(-xm[j]*np.outer(M[j],M[j])-ZY[j]/xm[j]**2)*d[j];T[j]=tail_half;tail=tail+(-xm[j]*np.outer(M[j],M[j])-ZY[j]/xm[j]**2)*d[j]
    for j in range(n-1):
        t=xm[j];mx=np.maximum(xm,t);cz=np.where(xm<t,xm-3*xm**2/t-2*xm/t,0.);cz[j]=.5*(t-3*t-2);ca=(3+mx)/2+(1+xm)**2/mx-xm
        G[j]=np.outer(e,e)+(D.T*(ca*xm**2*d))@D+(M.T*(cz*d))@M+T[j];G[j][0,0]+=X0**2/2*(1-2/t)-X0**3/t
    A=[xm[j]**2*d[j]*np.outer(D[j],D[j]) for j in range(n-1)];W=lambda z:xm**2*(D@z)**2*d
    return x,xm,d,G,np.array(A),W,D
def red(z,w,S):
    x,xm,d,G,A,W,D=S;return W(w)@np.einsum('jab,a,b->j',G,z,z)+W(z)@np.einsum('jab,a,b->j',G,w,w)
if __name__=='__main__':
    for X0,X1,n in ((1e-2,1e2,60),(1e-2,1e2,120),(1e-3,1e4,150),(1e-3,1e6,200)):
        S=setup(X0,X1,n);x,xm,d,G,A,W,D=S;mx=np.maximum.outer(xm,xm);best=(9,)
        for seed in range(6):
            g=np.random.default_rng(seed);w=np.cumsum(g.normal(size=n))*np.minimum(1,1/x)
            for it in range(60):
                ah=W(w);Mf=np.tensordot(ah,G,1)+np.tensordot(np.einsum('jab,a,b->j',G,w,w),A,1)
                Nf=np.tensordot((1+mx)@ah,A,1)+1e-13*np.eye(n)*np.trace(np.tensordot(ah,A,1))   # norm: int int a_f a_h (1+max)
                s,Q=np.linalg.eigh(Nf);ok=s>1e-12*s[-1];Q=Q[:,ok]/np.sqrt(s[ok]);e,U=np.linalg.eigh(Q.T@Mf@Q);w0=w;w=Q@U[:,0];w/=np.sqrt(W(w).sum())
            if e[0]<best[0]: best=(e[0],w0,w)
        print(X0,X1,n,'min R4/int int a_f a_h(1+max) = %.6f'%best[0]);
        for z in best[1:]: a=W(z);c=a/a.sum();print('   a mass quantiles x at',[float('%.3g'%xm[np.searchsorted(np.cumsum(c),p)]) for p in (.05,.25,.5,.75,.95)],'u_inf %.3g'%(z[-1]*x[-1]/np.sqrt(a.sum())))
