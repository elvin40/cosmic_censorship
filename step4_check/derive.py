"""Polar perturbations, symbolic l (Y''=-cot Y' - L Y). Linearized Ric - 2 dphi dphi from delta-Gamma, general l."""
import sympy as s
u,r,t,z,L=s.symbols('u r theta varphi L'); X=[u,r,t,z]; D=s.diff
F=lambda n:s.Function(n)(u,r)
be,V,ph=map(F,['be','V','ph']); Y=s.Function('Y')(t); Yt=D(Y,t); G=s.exp(2*be); S=s.sin(t); ct=s.cos(t)/S
Y2=-ct*Yt-L*Y; Y3=D(Y2,t).subs(D(Y,t,2),Y2)
def ang(q): return q.subs(D(Y,t,4),D(Y3,t)).subs(D(Y,t,3),Y3).subs(D(Y,t,2),Y2)
g0=s.Matrix([[-V/r*G,-G,0,0],[-G,0,0,0],[0,0,r**2,0],[0,0,0,r**2*S**2]]); gi=g0.inv()
G0=[[[sum(gi[a,d]*(D(g0[d,m],X[n])+D(g0[d,n],X[m])-D(g0[m,n],X[d])) for d in range(4))/2 for n in range(4)] for m in range(4)] for a in range(4)]
G0=[[[s.simplify(c) for c in b] for b in a] for a in G0]
R4=range(4)
def dRic(h,dphi):
    def cd(l,m,n): return D(h[m,n],X[l])-sum(G0[a][l][m]*h[a,n]+G0[a][l][n]*h[m,a] for a in R4)
    C=[[[ang(cd(l,m,n)) for n in R4] for m in R4] for l in R4]
    dG=[[[s.expand(sum(gi[a,d]*(C[m][d][n]+C[n][d][m]-C[d][m][n]) for d in R4)/2) for n in R4] for m in R4] for a in R4]
    tr=[sum(dG[a][a][m] for a in R4) for m in R4]
    def E(m,n):
        q=sum(D(dG[a][m][n],X[a]) for a in R4)-D(tr[m],X[n])
        q+=sum(G0[a][a][d]*dG[d][m][n]-G0[d][a][m]*dG[a][d][n]-G0[d][a][n]*dG[a][m][d] for a in R4 for d in R4)
        q+=sum(G0[d][m][n]*tr[d] for d in R4)
        return ang(q-2*D(ph,X[m])*D(dphi,X[n])-2*D(ph,X[n])*D(dphi,X[m]))
    # minus sign fix: nabla_a dG^a_mn = d + G^a_ad dG^d_mn - G^d_am dG^a_dn - G^d_an dG^a_md ; nabla_n tr_m = d_n tr_m - G^d_mn tr_d
    return E
br=r*D(ph,r)**2/2; w=D(r*V*D(ph,r),r)/(2*r**2)-D(ph,u)/r   # phi_ur from the wave equation
def red(q):
    for _ in range(3):
        q=q.subs(D(V,r,r),D(G,r)).subs(D(V,u,r),D(G,u)).subs(D(V,r),G).doit()
        q=q.subs(D(ph,u,r),w).subs(D(be,r,r),D(br,r)).subs(D(be,u,r),D(br,u)).subs(D(be,r),br).doit()
    return s.simplify(s.expand(q.subs(D(ph,u,r),w).doit()))
if __name__=='__main__':
    b,v,U,J,p=map(F,['b','v','U','J','p'])
    # Bondi gauge perturbation (first order in the amplitude)
    Att=Y2+L*Y/2; h=s.zeros(4)
    h[0,0]=-(v/r+2*b*V/r)*G*Y; h[0,1]=h[1,0]=-2*b*G*Y; h[0,2]=h[2,0]=-r**2*U*Yt
    h[2,2]=r**2*J*Att; h[3,3]=-r**2*S**2*J*Att
    E=dRic(h,p*Y)
    a=D(b,r)-r*D(ph,r)*D(p,r)
    bb=D(r**4*D(U,r)/G,r)-2*r**4*D(b/r**2,r)+r**2*(1-L/2)*D(J,r)-4*r**2*D(ph,r)*p
    c=D(v,r)-2*b*G-G/2*(L*(L-2)*J/2+2*L*b)+L/(2*r**2)*D(r**4*U,r)
    d=r*D(r*J,u,r)-D(r*V*D(J,r),r)/2-2*G*b+D(r**2*U,r)
    print('rr  ',red(E(1,1)-4*a/r*Y))
    print('rth ',red(E(1,2)-bb*Yt/(2*r**2)), '|',red(E(1,2)+bb*Yt/(2*r**2)))
    e2,e3=E(2,2),E(3,3)/S**2
    # background Ric_thth = 0, so no extra term from raising indices
    print('tr  ',red(e2+e3+2*c/G*Y),'|',red(e2+e3-2*c/G*Y))
    print('tf  ',red(e2-e3-2*Att*d/G),'|',red(e2-e3+2*Att*d/G))
    # wave equation: delta( d_m(sqrt(-g) g^mn d_n phi) )
    hi=gi*h*gi; sg=G*r**2*S; hh=sum(gi[i,j]*h[i,j] for i in R4 for j in R4)
    P0=[D(ph,x) for x in X]; W=0
    for m in R4: W+=D(sg*sum(gi[m,n]*D(p*Y,X[n])-hi[m,n]*P0[n]+hh/2*gi[m,n]*P0[n] for n in R4),X[m])
    e_=2*r*D(r*p,u,r)-D(r*V*D(p,r),r)-D(r*v*D(ph,r),r)-L*r**2*U*D(ph,r)+L*G*p
    print('wave',red(ang(W)/S+e_*Y),'|',red(ang(W)/S-e_*Y))
    # Gerlach-Sengupta invariants under a general polar gauge vector xi_A = zA Y, xi_a = r^2 M D_a Y
    z0,z1,M=map(F,['z0','z1','M']); xi=[z0*Y,z1*Y,r**2*M*Yt,0]
    dh=lambda m,n:ang(D(xi[m],X[n])+D(xi[n],X[m])-2*sum(G0[q][m][n]*xi[q] for q in R4))
    hA=[s.simplify(dh(A,2)/Yt) for A in (0,1)]
    # h_ab = r^2 (K q Y + GG D_aD_b Y): GG from thth - phph
    df=s.simplify(dh(2,2)-dh(3,3)/S**2); GG=s.simplify(df/(r**2*(Y2-ct*Yt)))
    pA=[s.simplify(hA[A]-r**2*D(GG,X[A])/2) for A in (0,1)]
    print('gauge: G ->',GG,' p_A ->',pA)
    xphi=sum(gi[A,B]*D(ph,X[A])*xi[B] for A in (0,1) for B in (0,1))/Y
    print('Phi change',s.simplify(xphi-sum(gi[A,B]*D(ph,X[A])*pA[B] for A in (0,1) for B in (0,1))))
    # GS condition k_A^A=0 on Bondi variables: must be equivalent to (d)
    pB=[-r**2*U-r**2*D(J,u)/2,-r**2*D(J,r)/2]
    kt=sum(gi[A,B]*(h[A,B]/Y-2*(D(pB[A],X[B])-sum(G0[q][A][B]*pB[q] for q in (0,1)))) for A in (0,1) for B in (0,1))
    kt=red(kt); print('k_A^A / (d) =',s.simplify(kt/red(d)))
    K=[z for z in ()]
    # Weyl Psi0 for l = d_r/g : C_{r a r b} l l trace-free = R_{rarb} trace-free part (Ric trace part removed)
    hr=[[0]*4 for _ in R4]
