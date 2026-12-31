"""Exact bilinear kernel of the second-order frequency shift along a null ray, vacuum, no symmetry.
Waves h=A exp(i p.x), A transverse traceless (T.A=0), p null (either time sign). Ray x=L s, L=(1,0,0,1).
rate(...)  : coefficient of exp(i(p1+p2).L s) in d(log omega)/ds at order A1*A2 (cross term).
parts      : [h2 term, position-shift term, velocity-shift term].  model = parts without h2."""
import numpy as np
eta=np.diag([-1.,1,1,1]); L=np.array([1.,0,0,1])
def wave(pp,pm,phi,sgn=1,pol=0.):
    """pp=rho(1+u), pm=rho(1-u)=D; pol=0: e_th e_th - e_ph e_ph (polarized)"""
    rho=(pp+pm)/2; u=(pp-pm)/(pp+pm); s=2*np.sqrt(pp*pm)/(pp+pm)
    n=np.array([s*np.cos(phi),s*np.sin(phi),u])
    et=np.array([0,u*np.cos(phi),u*np.sin(phi),-s]); ep=np.array([0,-np.sin(phi),np.cos(phi),0])
    A=np.cos(2*pol)*(np.outer(et,et)-np.outer(ep,ep))+np.sin(2*pol)*(np.outer(et,ep)+np.outer(ep,et))
    return sgn*np.array([-rho,*(rho*n)]),A.astype(complex)
def ric2(p,A,q,B):
    """cross term of MTW (35.58g) for TT waves, symmetrized over (A,p),(B,q); derivative -> i p"""
    def Q(p,A,q,B):   # first factor A(undiff. where h^{ab}), second B
        Au=eta@A@eta; Bm=B
        t=np.zeros((4,4),complex); tr=np.sum(Au*Bm)
        t+=0.5*tr*(-np.outer(p,q))
        qAq=q@Au@q; AB=Au@Bm         # AB^a_m
        t+=-tr*np.outer(q,q)-qAq*Bm+np.outer(q@Au@Bm,q)+np.outer(q,q@Au@Bm)
        # h_n^{a,b}(h_{am,b}-h_{bm,a})
        pq=p@eta@q
        X=A@eta@Bm                     # A_n^a B_{am}
        t+=(-pq*X).T
        t+=(np.outer(A@eta@q,p@eta@Bm)).T
        return t
    R=0.5*(Q(p,A,q,B)+Q(q,B,p,A)); return (R+R.T)/2
def h2(p,A,q,B):
    return -2*ric2(p,A,q,B)/(2*(p@eta@q))
def dx(p,A):
    a=1j*(p@L); acc=-eta@(1j*(p@L)*(A@L)-0.5j*p*(L@A@L)); return acc/a**2,acc/a
def parts(p,A,q,B):
    H=h2(p,A,q,B); k=p+q
    x1,v1=dx(p,A); x2,v2=dx(q,B)
    a=0.5j*k[0]*(L@H@L)
    b=0.5*((1j*q@x1)*(1j*q[0])*(L@B@L)+(1j*p@x2)*(1j*p[0])*(L@A@L))
    c=1j*q[0]*(L@B@v1)+1j*p[0]*(L@A@v2)
    return -np.array([a,b,c])         # log omega: p_t0=-1
def boundary(p,A,q,B):
    """second-order log omega(s) for observer d_t: coefficient (needs (p+q).L !=0)"""
    H=h2(p,A,q,B); r=parts(p,A,q,B).sum()/(1j*(p+q)@L)
    f=lambda p,A:-(0.5j*p[0]*(L@A@L))/(1j*p@L)
    return r-f(p,A)*f(q,B)+0.5*H[0,0]
if __name__=="__main__":
    # check 1: full Ricci tensor of eta+e h1+e^2 h2 by high-precision finite differences is O(e^3)
    import mpmath as mp
    mp.mp.dps=60
    p,A=wave(1.3,.7,.4,1,.3); q,B=wave(2.1,.5,1.9,-1,1.1); H12=h2(p,A,q,B); H11=0*H12 # self terms: p.p=0, ric2=0?
    print("self-term |Ric2(p,p)|",abs(ric2(p,A,p,A)).max(),"conj",abs(ric2(p,A,-p,A)-0).max())
    def g(x,e,e2):
        c=lambda k:mp.cos(sum(mp.mpf(float(k[i]))*x[i] for i in range(4)))
        c1,c2,c3=c(p),c(q),c(p+q)
        # real waves cos: cross term cos.cos -> (cos(p+q)+cos(p-q))/2
        c4=c(p-q)
        return mp.matrix(4,4)+mp.matrix([[eta[i,j]+e*(A[i,j].real*c1+e2*B[i,j].real*c2)+e*e*e2*(H12[i,j].real*c3+Hm[i,j].real*c4)/2 for j in range(4)] for i in range(4)])
    Hm=h2(p,A,-q,B)
    def ricci(x,e,e2):
        d=mp.mpf(10)**-12
        def D(F,m):
            y=list(x);y[m]+=d;z=list(x);z[m]-=d
            return y,z
        def Gam(x):
            G=g(x,e,e2)**-1; dg=[]
            for m in range(4):
                y=list(x);y[m]+=d;z=list(x);z[m]-=d; dg.append((g(y,e,e2)-g(z,e,e2))/(2*d))
            return [[[sum(G[a,s]*(dg[b][s,c]+dg[c][s,b]-dg[s][b,c]) for s in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
        G0=Gam(x); dG=[]
        for m in range(4):
            y=list(x);y[m]+=d;z=list(x);z[m]-=d;a1=Gam(y);a2=Gam(z)
            dG.append([[[(a1[a][b][c]-a2[a][b][c])/(2*d) for c in range(4)] for b in range(4)] for a in range(4)])
        return [[sum(dG[a][a][b][c]-dG[c][a][a][b]+sum(G0[a][a][s]*G0[s][b][c]-G0[a][c][s]*G0[s][a][b] for s in range(4)) for a in range(4)) for c in range(4)] for b in range(4)]
    x=[mp.mpf(1)/3,mp.mpf(1)/5,mp.mpf(2)/7,mp.mpf(1)/9]
    def cross(e):  # part odd in B: [R(+B)-R(-B)]/2 ; order e^2 must vanish up to rounding of float64 inputs
        a=ricci(x,e,1);b=ricci(x,e,-1)
        # subtract linear part (vanishes on shell) ; report /e^2
        return max(abs((a[i][j]-b[i][j])/2) for i in range(4) for j in range(4))/e**2
    for e in ['1e-2','1e-3','1e-4']: print("cross Ricci/e^2, e=",e,mp.nstr(cross(mp.mpf(e)),5))
