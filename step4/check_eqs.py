"""Symbolic check of the linearized polar (even) equations in Bondi gauge, l = 2 and 3,
on a spherical background with Ric = 2 dphi dphi. Every printed residual must be 0."""
import sympy as s, sys
u,r,y,e=s.symbols('u r theta e'); ph_=s.symbols('varphi')
X=[u,r,y,ph_]
f=lambda n:s.Function(n)(u,r)
be,V,ph,b,v,U,J,p=map(f,['be','V','ph','b','v','U','J','p'])
for l in (2,3):
    L=l*(l+1); Y=s.legendre(l,s.cos(y)); Yt=s.diff(Y,y); Ytt=s.diff(Y,y,2)
    A=Ytt+L*Y/2                       # Y_theta theta ; Y_phiphi = -sin^2 A
    B=be+e*b*Y; W=V+e*v*Y; Ut=e*U*Yt; P=ph+e*p*Y
    h1=1+e*J*A; h2=s.sin(y)**2*(1-e*J*A)
    g=s.zeros(4)
    g[0,0]=-W/r*s.exp(2*B)+r**2*h1*Ut**2; g[0,1]=g[1,0]=-s.exp(2*B)
    g[0,2]=g[2,0]=-r**2*h1*Ut; g[2,2]=r**2*h1; g[3,3]=r**2*h2
    lin=lambda q:s.series(q,e,0,2).removeO() if False else (q.subs(e,0)+e*s.diff(q,e).subs(e,0))
    g=g.applyfunc(lin); g0=g.subs(e,0); g1=g.diff(e); i0=g0.inv()
    gi=(i0-e*i0*g1*i0).applyfunc(s.simplify)
    Gam=[[[s.expand(lin(sum(gi[a,d]*(s.diff(g[d,m],X[n])+s.diff(g[d,n],X[m])-s.diff(g[m,n],X[d])) for d in range(4))/2)) for n in range(4)] for m in range(4)] for a in range(4)]
    def ric(m,n):
        q=sum(s.diff(Gam[a][m][n],X[a])-s.diff(Gam[a][m][a],X[n]) for a in range(4))
        q+=sum(Gam[a][a][d]*Gam[d][m][n]-Gam[a][n][d]*Gam[d][m][a] for a in range(4) for d in range(4))
        return q-2*s.diff(P,X[m])*s.diff(P,X[n])
    D=s.diff; G=s.exp(2*be)
    o0=lambda q:q.subs(e,0).doit(); o1=lambda q:s.diff(q,e).subs(e,0).doit()
    # background solved for beta_r and V_r
    bg={D(be,r):r*D(ph,r)**2/2}
    def red(q):
        for _ in range(4):
            q=q.subs(D(V,r,r),D(G,r)).subs(D(V,r),G).doit()
            q=q.subs(D(be,r,r),D(r*D(ph,r)**2/2,r)).subs(D(be,u,r),D(r*D(ph,r)**2/2,u)).subs(D(be,r),r*D(ph,r)**2/2).doit()
        return q
    Rrr,Rrt,Rtt,Rpp=ric(1,1),ric(1,2),ric(2,2),ric(3,3)
    E1=D(b,r)-r*D(ph,r)*D(p,r)
    E2=D(r**4/G*D(U,r),r)-2*r**4*D(b/r**2,r)+r**2*(1-s.Rational(L,2))*D(J,r)-4*r**2*D(ph,r)*p
    E3=D(v,r)-2*b*D(V,r)-G/2*(J*L*(L-2)/2+2*L*b)+s.Rational(L,2)/r**2*D(r**4*U,r)
    E4=r*D(r*J,u,r)-D(r*V*D(J,r),r)/2-2*G*b+D(r**2*U,r)
    z=s.simplify
    print(l,'rr',z(red(o1(Rrr)-4/r*E1.doit()*Y)))
    q=o1(Rrt)/Yt; c=z(red(q)-red(-E2.doit()/(2*r**2))); d=z(red(q)-red(E2.doit()/(2*r**2))); print(l,'rth',c,'|',d)
    tr=o1(Rtt/h1+s.sin(y)**2*0+Rpp/h2)
    for sg in (2,-2): print(l,'trace',sg,z(red(tr)-sg*red(E3.doit())/G*Y))
    tf=o1(Rtt/h1-Rpp/h2)/(2*A)
    for sg in (1,-1): print(l,'tf',sg,z(red(tf)-sg*red(E4.doit())/G))
