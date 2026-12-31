"""Bianchi I + first-order structure constants in D=4: Euler/Pontryagin densities, Weyl E,B of the Bianchi II modes, comparison with duality rotation."""
import sympy as sp, itertools
t,e=sp.symbols('t epsilon',positive=True); x,y,z=sp.symbols('x y z',real=True); X=(t,x,y,z); R=range(4)
p=sp.symbols('p1:4',real=True); lc=sp.LeviCivita
def geom(coframe,order=1):
    """coframe: 4x4 matrix e^a_mu. Return frame Riemann R_abcd (indices down, eta=diag(-1,1,1,1)) up to given order in e."""
    tr=lambda q: sp.series(sp.expand(q),e,0,order+1).removeO() if q.has(e) else q
    C=coframe; Ci=C.inv().applyfunc(lambda q:tr(sp.simplify(q))); eta=sp.diag(-1,1,1,1)
    # de^a = 1/2 c^a_bc e^b e^c
    def dform(a,b,c): return tr(sp.expand(sum((sp.diff(C[a,n],X[m])-sp.diff(C[a,m],X[n]))*Ci[m,b]*Ci[n,c] for m in R for n in R)))
    c=[[[eta[a,a]*dform(a,b,d) for d in R] for b in R] for a in R]
    # w_ab = w_abc e^c, de^a=-w^a_b e^b
    w=[[[sp.expand((c[a][b][d]-c[b][a][d]-c[d][a][b])/2) for d in R] for b in R] for a in R]
    # verify: c_a[bd] = -(w_adb - w_abd)... checked below
    for a,b,d in itertools.product(R,R,R):
        assert sp.simplify(c[a][b][d]-(w[a][b][d]-w[a][d][b]))==0
    D=lambda f,b: sum(Ci[m,b]*sp.diff(f,X[m]) for m in R)
    def Rm(a,b,c_,d):
        q=D(w[a][b][d],c_)-D(w[a][b][c_],d)
        q+=sum(w[a][b][f]*eta[f,f]*c[f][c_][d] for f in R)
        q+=sum(eta[f,f]*(w[a][f][c_]*w[f][b][d]-w[a][f][d]*w[f][b][c_]) for f in R)
        return sp.factor(tr(sp.expand(q)))
    P=[(a,b) for a in R for b in R if a<b]; out={}
    for A in P:
        for B in P:
            v=Rm(*A,*B)
            for s1,(a,b) in((1,A),(-1,A[::-1])):
                for s2,(f,g) in((1,B),(-1,B[::-1])): out[a,b,f,g]=s1*s2*v
    return lambda a,b,f,g: out.get((a,b,f,g),sp.Integer(0))
eta=sp.diag(-1,1,1,1)
def ricci(Rm): return sp.Matrix(4,4,lambda b,d: sp.expand(sum(eta[a,a]*Rm(a,b,a,d) for a in R)))
def weyl(Rm):
    r=ricci(Rm); s=sum(eta[a,a]*r[a,a] for a in R)
    return lambda a,b,c,d: Rm(a,b,c,d)-sp.Rational(1,2)*(eta[a,c]*r[b,d]-eta[a,d]*r[b,c]-eta[b,c]*r[a,d]+eta[b,d]*r[a,c])+s/6*(eta[a,c]*eta[b,d]-eta[a,d]*eta[b,c])
def EB(W):
    E=sp.Matrix(3,3,lambda i,j: sp.factor(sp.expand(W(i+1,0,j+1,0))))
    B=sp.Matrix(3,3,lambda i,j: sp.factor(sp.expand(sum(lc(i,k,l)*W(k+1,l+1,j+1,0) for k in range(3) for l in range(3))/2)))
    return E,B
if __name__=='__main__':
    n=sp.symbols('n1:4')
    # rotation-free coframe: e^k = t^pk (dx_k + eps n_k x_i dx_j)
    C=sp.diag(1,*[t**q for q in p])
    C[1,3]=t**p[0]*e*n[0]*y; C[2,1]=t**p[1]*e*n[1]*z; C[3,2]=t**p[2]*e*n[2]*x
    Rm=geom(C); W=weyl(Rm); E,B=EB(W)
    E0=E.subs(e,0).applyfunc(sp.factor); B1=B.diff(e).subs(e,0).applyfunc(sp.simplify); dE=E.diff(e).subs(e,0).applyfunc(sp.simplify)
    print('E0 (Weyl)',[sp.factor(E0[i,i]) for i in range(3)]); print('dE',dE); print('dB offdiag zero',all(sp.simplify(B1[i,j])==0 for i in range(3) for j in range(3) if i!=j))
    for k in range(3): print('dB from n%d'%(k+1),[sp.factor(sp.simplify(sp.diff(B1[i,i],n[k])/t**(2*p[k]-2))) for i in range(3)],'* t^(2p%d-2)'%(k+1))
    r1=ricci(Rm).diff(e).subs(e,0).applyfunc(sp.simplify); print('dRic =0 off shell in p:',r1==sp.zeros(4))
    # Euler density for general p
    def euler(Rm):
        r=ricci(Rm); s=sum(eta[a,a]*r[a,a] for a in R)
        return sum(eta[a,a]*eta[b,b]*eta[c,c]*eta[d,d]*Rm(a,b,c,d)**2 for a in R for b in R for c in R for d in R)-4*sum(eta[a,a]*eta[b,b]*r[a,b]**2 for a in R for b in R)+s**2
    C0=sp.diag(1,*[t**q for q in p]); R0=geom(C0,0); GB=sp.factor(sp.simplify(euler(R0)))
    print('Euler density, general p:',GB)
    print('with sum p=1:',sp.factor(GB.subs(p[2],1-p[0]-p[1])))
    W0=weyl(R0); E00,_=EB(W0)
    S=1-p[0]-p[1]; q2=1-(p[0]**2+p[1]**2+S**2); P=p[0]*p[1]*S
    print('|E|^2 - (-2P + q^4/6)/t^4, sum p=1:',sp.simplify(sum(E00[i,i]**2 for i in range(3)).subs(p[2],S)-(-2*P+q2**2/6)/t**4))
    # J: first variation and current
    J=sp.simplify(sum(E0[i,i]*B1[i,i] for i in range(3)).subs(p[2],S))
    for k in range(3): print('t^4 dJ/dn%d, sum p=1:'%(k+1),sp.factor(sp.simplify(sp.diff(J,n[k])*t**4/t**(2*(p[k] if k<2 else S)))))
    # fit dB1 = a*E0 + b*(2,-1,-1) p1^2 for vacuum u-parametrisation
    u=sp.symbols('u',positive=True); D=1+u+u*u; vac={p[0]:-u/D,p[1]:(1+u)/D,p[2]:u*(1+u)/D}
    a,b=sp.symbols('a b')
    for k in range(3):
        e0=[sp.simplify(E0[i,i].subs(vac)*t**2) for i in range(3)]
        d=[sp.simplify(sp.simplify(sp.diff(B1[i,i],n[k])/t**(2*p[k]-2)).subs(vac)) for i in range(3)]
        ff=[(2 if i==k else -1)*vac[p[k]]**2 for i in range(3)]
        sol=sp.solve([d[i]-a*e0[i]-b*ff[i] for i in range(3)],[a,b],dict=True)
        ratio=[sp.factor(sp.simplify(d[i]/e0[i])) for i in range(3)]
        print('vacuum k=%d: dB/E0 ='%(k+1),ratio,' fit a,b:',sol)
    for name,v in(('(-1,2,2)/3',[sp.Rational(-1,3),sp.Rational(2,3),sp.Rational(2,3)]),('(7,1,1)/9',[sp.Rational(7,9),sp.Rational(1,9),sp.Rational(1,9)])):
        s=dict(zip(p,v)); print(name,'rates',[-2*q for q in v],'Euler t^4',GB.subs(s)*t**4,'E0 t^2',[sp.simplify(E0[i,i].subs(s)*t**2) for i in range(3)],
          'dB/n t^2-2p',[[sp.simplify(sp.simplify(sp.diff(B1[i,i],n[k])/t**(2*p[k]-2)).subs(s)) for i in range(3)] for k in range(3)])
