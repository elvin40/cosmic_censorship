"""Exact structure of the polar matrices at the center s=0 (flat background, rational numbers). State Y=(F0,F1,F2,X0,X1,X2,B,y,u,V), scaled as in gsdp.Model with k=3.
Returns null vectors N (10x2), transformation T, and the solution K00=P (w3_FF(0),w3_XX(0))+Nu xi (the cross weight w3_FX must vanish at s=0) of the two linear conditions that make the matrix regular at s=0."""
import numpy as np, pickle, os
try: import sympy as sp
except ImportError: sp=None    # the cached tie is then required
H=os.path.dirname(os.path.abspath(__file__))
def flat(L):
    L=sp.Integer(L); I=sp.eye(12); F,F1,F2,X,X1,X2,B,y,u,V,F3,X3=[I[i,:] for i in range(12)]; h=sp.Rational(1,2); dF=F1-F; dX=X1-X
    A=sp.Matrix.vstack(F1-3*F,F2-2*F1,F3-F2,X1-3*X,X2-2*X1,X3-X2,B-3*B,-y-4*B-(1-L*h)*dX-3*y,2*u+2*y-3*u,2*((2+L)*B+L*(L-2)/4*X)-2*L*u-L*y-3*V)
    cF=-L*F; cX=4*B-2*u-2*y; c=sp.Matrix.vstack(cF,cX); c1=c+c[:,:10]*A; c2=c1[:,:10]*A; return A,c,c1,c2                  # c_{j+1}=(2-j)c_j+s c_j'+c_j A
IU=[(i,j) for i in range(10) for j in range(i,10)]
def tie(L):
    fn=H+'/cache/tie_%d.pkl'%L
    if os.path.exists(fn): return pickle.load(open(fn,'rb'))
    A,c,c1,c2=flat(L); assert c2[:,10:]==sp.zeros(2,2) and c1[:,10:]==sp.zeros(2,2); A0=A[:,:10]; Bi=A[:,10:]; N=-(A0.solve(Bi*6)); assert c2[:,:10]*N==sp.zeros(2,2)
    N=N*sp.diag(1/N[0,0],1/N[3,1]) if N[0,1]==0 and N[3,0]==0 else N; s6=sp.diag(6/sp.Integer(6),1)
    rows=[]; w=sp.Matrix(2,2,lambda i,j:0)
    # unknowns: k (55), w11,w12,w22
    def K(k): return sp.Matrix(10,10,lambda i,j:k[IU.index((min(i,j),max(i,j)))]*(1 if i==j else sp.Rational(1,2)))
    Mrows=[]
    for q in range(57):
        k=[sp.Integer(int(q==r)) for r in range(55)]; W=sp.diag(int(q==55),int(q==56)); Kq=K(k)
        e1=W*c2[:,:10]+Bi.T*Kq; e2=(Kq*A0+A0.T*Kq)*N; Mrows.append(list(e1)+list(e2))
    S=sp.Matrix(Mrows).T; R,piv=S.rref(); free=[j for j in range(57) if j not in piv]; assert all(j in free for j in (55,56)),free
    P=sp.zeros(55,57)
    for r,p in enumerate(piv):
        for f in free: P[p,f]=-R[r,f]
    for f in free:
        if f<55: P[f,f]=1
    ff=[f for f in free if f<55]; out=dict(N=np.array(N,float),P=np.array(P[:,55:],float),Nu=np.array(P[:,ff],float)); os.makedirs(H+'/cache',exist_ok=True); pickle.dump(out,open(fn,'wb')); return out
if __name__=='__main__':
    from gsdp import *
    for L in (12,):
        t=tie(L); print('N',t['N'].T.round(4),'free',t['Nu'].shape)
        one=np.ones(NC); g={k:v*one for k,v in dict(q=4.,qt=0,mh=0,mht=0,be=1,bet=0,n=0,nt=0).items()}; m=Model(L,0.,3,0,g); A,c,c1,c2=flat(L); print(abs(m.A[...,3]-np.array(A,float)).max(),[abs(m.c[i+1][...,3]-np.array(x,float)).max() for i,x in enumerate((c,c1,c2))])
