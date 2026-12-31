"""Section 1 and 2: identities for a homothety K, and the search for a replacement of the Ehlers mode. Exact rational arithmetic."""
from jets import *
import sympy as sp
def data(geo,K):
    k=geo.low(K); H=geo.dform(k); S=geo.star(H); iK=lambda F:[su(K[a]*F[a][b] for a in R4) for b in R4]
    return k,H,S,iK(H),iK(S),su(K[a]*k[a] for a in R4)
bg=[('Kasner',lambda p:kasner(p),[(1,Q(1,2),Q(2,3),Q(-3,5)),(Q(3,2),Q(1,3),Q(-2,5),Q(1,7)),(2,-1,Q(1,3),Q(1,2)),(Q(1,2),2,1,Q(1,5))]),
    ('F(2,1/2)',lambda p:fam(2,Q(1,2),p),[(1,Q(1,2),Q(1,3),Q(-1,5)),(Q(3,2),Q(-1,4),Q(2,5),Q(1,3)),(Q(1,2),Q(1,5),Q(1,2),1),(2,Q(1,2),Q(-1,3),Q(-1,2))])]
z=lambda T:max((abs(a.v()) for a in T),default=0)
for name,f,pts in bg:
    rows={'w4':[], 'w2':[]}
    for n,p in enumerate(pts):
        geo,K,X=f(p); k,H,S,a,w,lam=data(geo,K); g=geo.g
        if n==0:
            R=geo.riem(); print(name,'Ric=0:',z([su(R[c][m][c][b] for c in R4) for m in R4 for b in R4])==0)
            LK=[[su(K[q]*g[i][l].d(q)+g[q][l]*K[q].d(i)+g[i][q]*K[q].d(l) for q in R4)-2*g[i][l] for l in R4] for i in R4]; print(' L_Kg=2g:',z(sum(LK,[]))==0)
            dw=geo.dform(w); print(' d(omega)=2*dK:',z([dw[i][l]-2*S[i][l] for i in R4 for l in R4])==0,'; nonzero:',z(sum(S,[]))!=0)
            dl=[lam.d(i) for i in R4]; print(' dlam=2K-i_KH:',z([dl[i]-2*k[i]+a[i] for i in R4])==0)
            div=lambda v:su(geo.G[i][l]*geo.D1(v)[i][l] for i in R4 for l in R4)
            print(' div(lam^-2 omega)=0:',z([div([q/lam**2 for q in w])])==0)
            print(' lam box lam = |dlam|^2-|omega|^2+4 lam:',z([lam*div(dl)-geo.dot(dl,dl)+geo.dot(w,w)-4*lam])==0, 'K.omega=0:',z([su(K[i]*w[i] for i in R4)])==0)
            # curl of omega on the quotient: lam *dK = -(..) : S = (K^w + *(K^a))/lam up to signs
            Kw=[[k[i]*w[l]-k[l]*w[i] for l in R4] for i in R4]; Ka=geo.star([[k[i]*a[l]-k[l]*a[i] for l in R4] for i in R4])
            print(' lam*dK=K^omega+s*(K^a), s:',[s for s in(1,-1) if z([lam*S[i][l]-Kw[i][l]-s*Ka[i][l] for i in R4 for l in R4])==0])
        sym=lambda u,v:[[u[i]*v[l]+u[l]*v[i] for l in R4] for i in R4]; mul=lambda s,h:[[s*h[i][l] for l in R4] for i in R4]
        U=geo.up2(H); I1=su(U[i][l]*H[i][l] for i in R4 for l in R4); I2=su(U[i][l]*S[i][l] for i in R4 for l in R4); ww=geo.dot(w,w); aa=geo.dot(a,a)
        H2=[[su(H[i][m]*geo.G[m][q]*H[l][q] for m in R4 for q in R4) for l in R4] for i in R4]
        base4={'lam g':mul(lam,g),'KK':sym(k,k),'Kw':sym(k,w),'Ka':sym(k,a),'aa':sym(a,a),'aw':sym(a,w),'ww':sym(w,w),'|w|2 g':mul(ww,g),'|a|2 g':mul(aa,g),'lam H2':mul(lam,H2)}
        inv={'':j(1),'*I1':I1,'*I2':I2}
        w4={n1+n2:mul(s,h) for n1,h in base4.items() for n2,s in inv.items()}
        w2={n1+n2+'/lam':mul(s/lam,h) for n1,h in base4.items() for n2,s in inv.items()}
        for key,B in(('w4',w4),('w2',w2)):
            L=[geo.riclin(h) for h in B.values()]
            rows[key]+=[[sp.Rational(l[i][m].v().numerator,l[i][m].v().denominator) for l in L] for i in R4 for m in range(i,4)]
        if n==0: print(' max|linRic| of K.omega (weight 4):',float(z(sum(geo.riclin(base4['Kw']),[]))),' of K.omega/lam (weight 2):',float(z(sum(geo.riclin(w2['Kw/lam']),[]))))
    for key,B in(('w4',w4),('w2',w2)):
        ns=sp.Matrix(rows[key]).nullspace(); print(' ',key,'ansatz size',len(B),'equations',len(rows[key]),'null space',len(ns))
        for v in ns: print('    ',{a:str(c) for a,c in zip(B,v) if c})
