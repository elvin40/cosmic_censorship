"""Echoing form of the curvature identity.  A^i=(1/2)eps_ijk w_jk + i w^i_0 (complex so(3) connection), F^i=dA^i+(1/2)eps_ijk A^j A^k.
Claim: int_D F^i F^i = oint_{dD} [ phi^A D_a phi^A + (a-a1)(da+da1) ], a=A'^3, phi=(A'^1,A'^2) in a frame adapted to a null direction field l on dD,
a1 = the same component of the trivial connection of an invariant global frame.  Test: Kasner, dD={|y|=rho}, x_i=t^(1-p_i) y_i, one e-fold in t."""
import sympy as sp,numpy as np
from numpy.polynomial.legendre import leggauss
T,th,ph=X=sp.symbols('T th ph',real=True);rho=sp.Rational(7,5)
def run(p,cplx):
    t=sp.exp(T);n=sp.Matrix([sp.cos(th),sp.sin(th)*sp.cos(ph),sp.sin(th)*sp.sin(ph)]);x=[t**(1-p[i])*rho*n[i] for i in range(3)]
    A=[[sp.I*p[i]*t**(p[i]-1)*sp.diff(x[i],v) for v in X] for i in range(3)]            # 1-forms on dD, global frame
    # adapted frame: rows = e1',e2',n ; optional extra complex rotation moves the null direction l and its companion
    R=sp.Matrix([sp.diff(n,th).T,(sp.diff(n,ph)/sp.sin(th)).T,n.T]);
    c,s=sp.cosh(cplx*sp.sin(th)**2*sp.cos(2*ph+0)),sp.sinh(cplx*sp.sin(th)**2*sp.cos(2*ph))
    # a rotation by the imaginary angle about the fixed axis (global frame) : a boost field, smooth on the sphere, homotopic to the identity
    B=sp.Matrix([[c,sp.I*s,0],[-sp.I*s,c,0],[0,0,1]]); M=R*B
    f=lambda E:sp.lambdify(X,E,'numpy')
    dM=[sp.diff(M,v) for v in X]
    return [f(A),f([[sp.diff(A[i][m],X[k]) for m in range(3)] for i in range(3) for k in range(3)]),f(M),[f(q) for q in dM],[[f(sp.diff(q,v)) for v in X] for q in dM]]
eps=np.zeros((3,3,3));eps[0,1,2]=eps[1,2,0]=eps[2,0,1]=1;eps[0,2,1]=eps[2,1,0]=eps[1,0,2]=-1
def boundary(p,cplx,Nt=40,Np=48,NT=4):
    fA,fdA,fM,fdM,fddM=run(p,cplx);c,w=leggauss(Nt);tt=np.pi*(c+1)/2;w=w*np.pi/2;tot=0;tx,tw=leggauss(NT)
    for T0,wT in zip((tx+1)/2,tw/2):
      for q,wq in zip(tt,w):
        for f in np.arange(Np)*2*np.pi/Np+.01:
            a=(T0,q,f);A=np.array(fA(*a),complex);dA=np.array(fdA(*a),complex).reshape(3,3,3);M=np.array(fM(*a),complex);d=np.array([g(*a) for g in fdM],complex)
            dd=np.array([[h(*a) for h in r] for r in fddM],complex)                                  # dd[m][k]=d_k d_m M
            # A'^i = M A + mc, mc^i=-(1/2)eps_ijk (dM M^T)_jk * sgn ; sign fixed by flatness, checked below
            mcm=np.einsum('mij,kj->mik',d,M);mc=SG*.5*np.einsum('ijk,mjk->im',eps,mcm)
            dmc=SG*.5*np.einsum('ijk,mnjk->inm',eps,np.einsum('mnij,kj->mnik',dd,M)+np.einsum('mij,nkj->mnik',d,d))      # [i][n][m]=d_n mc_m
            A1=np.einsum('ij,jm->im',M,A)+mc;dA1=np.einsum('nij,jm->inm',d,A)+np.einsum('ij,jnm->inm',M,dA)+dmc
            cu=lambda D:np.einsum('nmk,nm->k',eps,D) ; W=lambda u,D:u@cu(D)                             # u ^ dv
            w3=lambda u,v,z:np.einsum('ijk,i,j,k',eps,u,v,z)
            fl=np.array([cu(dmc[i])+.5*np.einsum('ijk,abc,jb,kc->ia',eps,eps,mc,mc)[i] for i in range(3)]);assert abs(fl).max()<1e-7*(1+abs(dmc).max()),abs(fl).max()
            p1,p2,a3=A1;tot+=wT*wq*2*np.pi/Np*(W(p1,dA1[0])-w3(p1,a3,p2)+W(p2,dA1[1])+w3(p2,a3,p1)+W(a3-mc[2],dA1[2]+dmc[2]))
    return -tot                                   # outward orientation: dr first, so dD carries -(T,th,ph)
SG=1
def bulk(p): p=[float(q) for q in p];return -2j*sum((p[j]*p[k])**2 for j,k in((0,1),(1,2),(0,2)))*4/3*np.pi*float(rho)**3
if __name__=="__main__":
    r=sp.Rational
    try: boundary((r(-1,3),r(2,3),r(2,3)),0,4,4,1)
    except AssertionError: SG=-1
    print("sign of the Maurer-Cartan term",SG)
    for p in ((r(-1,3),r(2,3),r(2,3)),(r(-2,7),r(3,7),r(6,7))):
        for c in (0,r(3,10),r(3,5)):
            print(p,"boost",c,"boundary",np.round(boundary(p,c,24,24,3),6),"bulk",np.round(bulk(p),6));assert abs(boundary(p,c,24,24,3)-bulk(p))<1e-5
