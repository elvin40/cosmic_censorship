"""Curvature invariants. Weyl Q=E+iB relative to the normal of s=const; I=tr Q^2, J=tr Q^3 (type D with Psi2: I=6 Psi2^2, J=-6 Psi2^3 up to sign)."""
from vs import *
@nb.njit(cache=True)
def riem_all(U):
    P=U.shape[0]; W=np.zeros((P,4,4,4,4)); GG=np.zeros((P,4,4)); Gam=np.zeros((P,4,4,4))
    for p in range(P):
        g=np.zeros((4,4)); d=np.zeros((4,4,4)); h=np.zeros((4,4,4,4)); unpack(U[p],g,d,h); G=inv4(g); lo,up=chris(G,d); GG[p]=g; Gam[p]=up
        for c in range(4):
            for a in range(4):
                for e in range(4):
                    for b in range(4):
                        t=(h[a,e,c,b]+h[c,b,a,e]-h[c,e,a,b]-h[a,b,c,e])/2
                        for f in range(4): t+=lo[f,a,e]*up[f,c,b]-lo[f,c,e]*up[f,a,b]
                        W[p,c,a,e,b]=t
    return W,GG,Gam
import itertools
LC=np.zeros((4,)*4)
for p in itertools.permutations(range(4)): LC[p]=np.linalg.det(np.eye(4)[list(p)])
def IJ(U):
    """tr Q^2, tr Q^3 from the self-dual part of the curvature operator; no frame"""
    W,g,_=riem_all(U); Gi=np.linalg.inv(g); P=len(U); sg=np.sqrt(-np.linalg.det(g))
    M=np.einsum('pabcd,pae,pbf->pefcd',W,Gi,Gi,optimize=True)
    st=np.einsum('pefcd,abef->pabcd',M,LC,optimize=True)*0.5*sg[:,None,None,None,None]   # eps_{abef}W^{ef}_{cd}/2
    st=np.einsum('pabcd,pae,pbf->pefcd',st,Gi,Gi,optimize=True)
    M=((M-1j*st)/4).reshape(P,16,16); M2=M@M
    return np.einsum('pii->p',M2),np.einsum('pij,pji->p',M2,M),g[:,0,0]
def summary(S,c):
    z=np.linspace(-1,1,401); x=0*z; U=S.B.jets(x,z)@c; I,J,V=IJ(U); m=V<0; P=np.sqrt(I/6+0j)*V   # |Psi2 V| on the axis
    k=np.argmax(np.abs(P)*m); ph=np.angle((P*P)[k])/2; 
    pm=float(np.abs(P[m]).min()) if m.any() else np.nan; pk=float(abs(P[k]))
    I,J,V=IJ(S.Jf@c); m=V<0; D=np.abs(1-6*J*J/I**3)[m] if m.any() else np.array([np.nan])
    return dict(psi=pk,phase=float(min(abs(ph),abs(ph-np.pi),abs(ph+np.pi))),psimin=pm,D=float(np.median(D)),amp=float(np.sqrt(np.median(np.abs(I[m])*V[m]**2)) if m.any() else np.nan),q=float(S.bq(c)[0].max()))
def lift(S,T,c):
    ix={d:i for i,d in enumerate(T.B.dof)}; o=np.zeros(T.B.N)
    for d,v in zip(S.B.dof,c): o[ix[d]]=v
    return o
if __name__=='__main__':
    S=Solver(6); print(summary(S,S.fit(cone(4/3,1/3,1.2,4.8))),summary(S,S.fit(FLAT)))
