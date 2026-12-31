# Small checks for REVIEW_STRONG.md
import numpy as np, sympy as sp
from scipy.integrate import quad
from scipy.sparse import lil_matrix
from scipy.sparse.csgraph import dijkstra
# 1. Kerr, r-<r<r+: causal => |dtheta| <= dr/sqrt(-Delta). Total polar angle from r+ down to r1
for a in (0.1,0.6,0.99):
    rp,rm=1+np.sqrt(1-a*a),1-np.sqrt(1-a*a)
    out=[]
    for f in (0.5,0.1,0.01,0):
        r1=rm+f*(rp-rm)
        # r=mid+h cos x, dr/sqrt(-Delta)=dx
        out.append(np.arccos(2*f-1)/np.pi)
    g=quad(lambda r:1/np.sqrt((rp-r)*(r-rm)),rm+.1*(rp-rm),rp)[0]/np.pi
    print("a",a,"angle/pi at (r1-r-)/(r+-r-)=.5,.1,.01,0:",np.round(out,4),"quad .1:",round(g,4))
# 2. Carter form of the Kerr metric: verify the coefficient of dtheta^2 and dr^2 and the two squares
t,r,th,M,a=sp.symbols('t r theta M a',real=True)
S=r**2+a**2*sp.cos(th)**2; D=r**2-2*M*r+a**2; s=sp.sin(th)
gtt=-D/S+s**2*a**2/S; gtp=D/S*a*s**2-s**2/S*a*(r**2+a**2); gpp=-D/S*a**2*s**4+s**2/S*(r**2+a**2)**2
print("Carter form:",sp.simplify(gtt+(1-2*M*r/S)),sp.simplify(gtp+2*M*a*r*s**2/S),
      sp.simplify(gpp-s**2*(r**2+a**2+2*M*r*a**2*s**2/S)))
# 3. Wrinkled disc: graph f=(1-del)*min(dist to net, dist to boundary) over the unit disc in Minkowski 2+1
def diam(N,dl,m=8):
    h=1/(N*m); n=int(1/h); xs=np.arange(-n,n+1)*h
    X,Y=np.meshgrid(xs,xs,indexing='ij'); R=np.hypot(X,Y); ok=R<=1
    dx=np.abs(X*N-np.round(X*N))/N; dy=np.abs(Y*N-np.round(Y*N))/N
    F=(1-dl)*np.minimum(np.hypot(dx,dy),1-R)
    idx=-np.ones(X.shape,int); idx[ok]=np.arange(ok.sum()); A=lil_matrix((ok.sum(),)*2)
    I,J=np.nonzero(ok)
    for di,dj in [(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(2,-1),(1,-2)]:
        i2,j2=I+di,J+dj; k=(i2>=0)&(i2<X.shape[0])&(j2>=0)&(j2<X.shape[1]); k[k]&=ok[i2[k],j2[k]]
        p,q=(I[k],J[k]),(i2[k],j2[k])
        L=np.sqrt(np.maximum((di*di+dj*dj)*h*h-(F[p]-F[q])**2,1e-16))
        for u,v,l in zip(idx[p],idx[q],L): A[u,v]=l
    A=A.tocsr(); src=idx[n,n]
    return 2*dijkstra(A,directed=False,indices=src).max()
print("flat disc: intrinsic diameter 2. Upper bound for the wrinkled disc:")
for N in (4,8):
    for dl in (.3,.1,.01,.001): print(" N",N,"delta",dl,"2*radius",round(diam(N,dl),3),"C*sqrt(delta):",round(np.sqrt(2*dl),3))
# 4. Kasner (-1,2,2)/3: Psi0,Psi1 along k=e0+e1; E=diag(p(1-p))/T^2,B=0; expansion 2p_y/T
for p in ([-1/3,2/3,2/3],[-2/7,3/7,6/7]):
    E=np.diag([x*(1-x) for x in p]); best=9
    for th0 in np.linspace(0,np.pi,181):
        for ph in np.linspace(0,np.pi,181):
            n=np.array([np.cos(th0),np.sin(th0)*np.cos(ph),np.sin(th0)*np.sin(ph)])
            e=np.array([-np.sin(th0),np.cos(th0)*np.cos(ph),np.cos(th0)*np.sin(ph)]); f=np.cross(n,e)
            # B=0: Psi0 ~ E_mm (m=e+if), Psi1 ~ E_nm
            m=e+1j*f; best=min(best,abs(m@E@m)**2+abs(n@E@m)**2)
    print("exponents",np.round(p,3),"trace E",round(np.trace(E),12),"min |Psi0|^2+|Psi1|^2:",round(best,8))
