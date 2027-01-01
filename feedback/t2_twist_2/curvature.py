"""Normalized curvature of T^2 vacuum metrics with twist, from the ADM data of an areal slice.
Frame: e_th, e_x, e_y orthonormal (e_x along d_x), N = lapse of tau=-ln R, Y = N e_th.
k = N K contraction positive. E_ij = Ric_ij + trK K_ij - K_il K_lj (vacuum Gauss), B = curl K. Kretschmann = 8(|E|^2-|B|^2).
Everything is multiplied by N^2. Derivatives: Y of the state variables; Y ln w = z.J; Y ln N from lapse (found below)."""
import sympy as sp
zP,zQ,JP,JQ,w=sp.symbols('zP zQ JP JQ w'); sw=sp.symbols('sw',positive=True) # sw=sqrt(w)
dz=sp.symbols('YzP YzQ YJP YJQ'); g=sp.symbols('g') # g=Y ln alpha
Yd={zP:dz[0],zQ:dz[1],JP:dz[2],JQ:dz[3],sw:sw*(zP*JP+zQ*JQ)/2}
Y=lambda f:sum(sp.diff(f,a)*b for a,b in Yd.items())
# spatial frame: e_th = (1/a)(d_th - H-shifts), e_x=e^{-U}dx, e_y=(e^U/R)(dy-A dx).  a=e^{nu-U}; N=R sqrt(alpha) a
# commutators on slice (N*): [e_th,e_x]= -(e_th U) e_x ; [e_th,e_y]=(e_th U)e_y -(e^{2U}A_th/(a R)) e_x ; shifts G,H theta-dependence only gives no orbit term
# (G,H depend on theta,R but d_th acts; [d_x,e_th]=0), 2 N e_th U = J_P, N e^{2U}A_th/(aR)=J_Q
p,q=JP/2,JQ
# connection of the slice, n-normalized: C[i][j][k]: [e_i,e_j]=C_ij^k e_k (times N); order th,x,y
C=[[[0]*3 for _ in range(3)] for _ in range(3)]
C[0][1][1]=-p; C[1][0][1]=p; C[0][2][2]=p; C[2][0][2]=-p; C[0][2][1]=-q; C[2][0][1]=q
# Gam[i][j][k]=<nabla_{e_i}e_j,e_k>
G=[[[sp.Rational(1,2)*(C[i][j][k]-C[j][k][i]+C[k][i][j]) for k in range(3)] for j in range(3)] for i in range(3)]
# N-scaling: e_th(f/N)=(Y f - f Y ln N)/N^2
e=zP**2+zQ**2+JP**2+JQ**2; kth=((zP-1)**2+zQ**2+JP**2+JQ**2-1+sw**2)/4
# N=R^2 sqrt(w)e^{-U}/K => Y ln N = Y ln w/2 - J_P/2
LN=(zP*JP+zQ*JQ)/2-JP/2
def D(i,f): return (Y(f)-f*LN) if i==0 else 0
K=lambda s1,s2:sp.Matrix([[kth,0,s1*sw/2],[0,zP/2,s2*zQ/2],[s1*sw/2,s2*zQ/2,1-zP/2]])
R3=range(3)
def Ric():
    M=sp.zeros(3)
    for j in R3:
        for k in R3:
            M[j,k]=sum(D(i,G[j][k][i])-D(j,G[i][k][i]) + sum(G[j][k][l]*G[i][l][i]-G[i][k][l]*G[j][l][i]-C[i][j][l]*G[l][k][i] for l in R3) for i in R3)
    return M.applyfunc(sp.expand)
def cov(K):  # nabla_i K_jk
    return [[[D(i,K[j,k])-sum(G[i][j][l]*K[l,k]+G[i][k][l]*K[j,l] for l in R3) for k in R3] for j in R3] for i in R3]
Rc=Ric(); print('scalar+|J|^2/2 :',sp.simplify(Rc.trace()+(JP**2+JQ**2)/2),' asym:',sp.simplify(Rc-Rc.T))
best=None
for s1 in(1,-1):
  for s2 in(1,-1):
    Km=K(s1,s2); DK=cov(Km); tr=Km.trace()
    mom=[sp.simplify(sum(DK[i][i][k] for i in R3)-D(k,tr)) for k in R3]
    print(s1,s2,'momentum:',mom)
    if all(m==0 for m in mom): best=Km,DK
Km,DK=best
E=(Rc+Km.trace()*Km-Km*Km).applyfunc(sp.expand)
B=sp.zeros(3)
for i in R3:
  for j in R3: B[i,j]=sp.expand(sum(sp.LeviCivita(i,k,l)*DK[k][l][j] for k in R3 for l in R3))
print('trE',sp.simplify(E.trace()),'trB',sp.simplify(B.trace()),'B asym',sp.simplify(B-B.T))
F=sp.expand(8*sum(E[i,j]**2-B[i,j]**2 for i in R3 for j in R3))
if __name__=='__main__':
    print('E',E.applyfunc(sp.factor)); print('B',B.applyfunc(sp.factor))
    hom={JP:0,JQ:0,zQ:0,**{d:0 for d in dz}}
    print('homog F',sp.factor(F.subs(hom)))
    print('pol E',E.subs({zQ:0,JQ:0,dz[1]:0,dz[3]:0}).applyfunc(sp.factor)); print('pol B',B.subs({zQ:0,JQ:0,dz[1]:0,dz[3]:0}).applyfunc(sp.factor))
    ze,b,ep=sp.symbols('zeta b epsilon')
    # flat state, quasi-static values: zQ=0,JQ=-b/2,JP=0,YzQ=b,YJP=b^2/2,YzP=0,YJQ=0 (weights zeta,b:1, w:2)
    c=F.subs({zP:2+ep*ze,zQ:0,JP:0,JQ:-ep*b/2,sw:ep*sw,dz[0]:0,dz[1]:ep*b,dz[2]:ep**2*b**2/2,dz[3]:0})
    c=sp.expand(c); print('center F order 1,2:',[sp.factor(c.coeff(ep,i)) for i in (0,1,2,3)])
