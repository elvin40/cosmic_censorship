# Fourth-order coefficient W4 of W = 1 - e^{-K} at ray arrival (formula: AUDIT_ASTRA.md Section 5.1). (E) near zero amplitude <=> W4 >= 0.
import sys,numpy as np
def W24(h,V=1.0):
    n=len(h);x=np.linspace(0,V,n);dx=x[1]-x[0]
    C1=np.concatenate([[0],np.cumsum((h[1:]+h[:-1])/2)*dx]);C2=np.concatenate([[0],np.cumsum((h[1:]**2+h[:-1]**2)/2)*dx])
    L=x[None,:]-x[:,None]                      # w-u, rows u, cols w
    up=L>0;Ls=np.where(up,L,1.)
    M=np.where(up,(C1[None,:]-C1[:,None])/Ls,0.)
    Var=np.where(up,(C2[None,:]-C2[:,None])-Ls*M*M,0.);Var=np.maximum(Var,0.)
    Q=np.where(up,Var/Ls**2,0.)
    w=np.full(n,dx);w[0]=w[-1]=dx/2
    def corner(F):   # S[k] = int_0^{x_k} du int_{x_k}^V dw F(u,w)
        G=F*w[:,None]*w[None,:]
        P=np.cumsum(G,axis=0);P=np.cumsum(P[:,::-1],axis=1)[:,::-1]   # P[a,b]=sum_{i<=a,j>=b}
        S=np.array([P[k,k]-0.5*(G[k,k:].sum()+G[:k+1,k].sum())+0.25*G[k,k] for k in range(n)])
        return S
    psi3_d=h*corner(Q)-corner(Q*M)             # as function of d
    r=x;H1=h[::-1].copy();psi3=psi3_d[::-1].copy()   # r = V-d
    H3=np.gradient(psi3,dx,edge_order=2)
    def Z(H):
        c=np.concatenate([[0],np.cumsum((H[1:]+H[:-1])/2)*dx]);a=np.empty(n);a[1:]=c[1:]/r[1:];a[0]=H[0];return H-a
    Z1,Z3=Z(H1),Z(H3)
    def Ar(f):   # int_0^r f dt/t, f ~ O(t^2) near 0
        g=np.zeros(n);g[1:]=f[1:]/r[1:];return np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2)*dx])
    A2=Ar(Z1*Z1);A4=2*Ar(Z1*Z3)
    mean=lambda f:np.sum(f*w)/V
    return mean(A2),mean(A4)+.5*mean(A2*A2)-mean(A2)**2
if __name__=='__main__':
    for n in (201,401,801):
        x=np.linspace(0,1,n)
        tests={'gauss':np.exp(-((x-.5)/.15)**2),'x':x,'x^2':x*x,'two opp':np.exp(-((x-.3)/.1)**2)-.7*np.exp(-((x-.7)/.08)**2),'sin':np.sin(12*x),'step':np.tanh(30*(x-.5))}
        print(n,{k:tuple(float('%.6g'%t) for t in W24(v)) for k,v in tests.items()})
