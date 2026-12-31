"""(I) symbolic: tube equations (2.2)-(2.4) of NECK2.md against the vacuum constraints of the spacelike tube
      q=b^2dt^2+A^2dx^2+B^2dphi^2, polarized axisymmetric, general X. (II) numerical: explicit thinning family F_a."""
import sympy as s, numpy as np, scipy.linalg as sl
t,x=s.symbols('t x'); F=lambda n:s.Function(n)(t,x)
A,B,f,eta,tau,sig,X,kap=map(F,['A','B','f','eta','tau','sig','X','kap'])
# alpha=1. chi_+ = diag(tau,-tau) mixed; chi_- = diag(sig-eta/2,-sig-eta/2); d_t g = 2chi_+ - f chi_-
At=A*(tau-f*(sig-eta/2)/2); Bt=B*(-tau-f*(-sig-eta/2)/2)
b=s.sqrt(2*f); d=lambda e,v:s.diff(e,v)
def red(e): return s.simplify(e.doit().subs({d(A,t):At,d(B,t):Bt}).doit())
Z=X-d(s.log(b),x)                                    # K(r,.)
krr=(kap-d(s.log(b),t))/b
k1=tau/b+b/4*(sig-eta/2); k2=-tau/b+b/4*(-sig-eta/2) # k_S = chi_+/b + (b/4)chi_-
c=(t,x,s.Symbol('p')); q=s.diag(b**2,A**2,B**2); qi=q.inv()
G=[[[sum(qi[i,l]*(d(q[l,j],c[k])+d(q[l,k],c[j])-d(q[j,k],c[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
Ric=lambda j,k:sum(d(G[i][j][k],c[i])-d(G[i][j][i],c[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(3)) for i in range(3))
R=sum(qi[i,i]*Ric(i,i) for i in range(3))
M=s.Matrix([[krr,b*Z/A**2*0+Z/b,0],[b*Z/A**2,k1,0],[0,0,k2]])   # M^i_j
tr=krr+k1+k2; KK=krr**2+k1**2+k2**2+2*Z**2/A**2
Ham=R+tr**2-KK
mom=lambda j:sum(d(M[i,j],c[i])+sum(G[i][i][l]*M[l,j]-G[l][i][j]*M[i,l] for l in range(3)) for i in range(3))-d(tr,c[j])
K=-d(d(B,x)/A,x)/(A*B); div=lambda w:d(B/A*w,x)/(A*B); lap=lambda u:div(d(u,x))
E1=-lap(f)+2*X*d(f,x)/A**2+(K-X**2/A**2+div(X))*f-2*tau**2
E2=-d(eta,t)-kap*eta-f/2*(2*sig**2+eta**2/2)+2*(K-X**2/A**2-div(X))
dv=lambda w:d(w,x)+2*w*d(B,x)/B                       # divergence of diag(w,-w)
E3=-d(X,t)+d(kap,x)-dv(tau)-f*eta/2*X-(d(f*sig/2,x)+f*sig*d(B,x)/B)+sig*d(f,x)*0 
def num(e,seed):                                     # evaluate at random jets
    r=np.random.default_rng(seed); e=e.doit()
    for _ in range(4): e=e.subs({d(A,t):At,d(B,t):Bt}).doit()
    at=sorted(e.atoms(s.Derivative),key=lambda z:-z.derivative_count); m={a:s.Float(r.uniform(.3,1.2),40) for a in at+[A,B,f,eta,tau,sig,X,kap]}
    return e.subs({a:m[a] for a in at}).subs(m)
if __name__=="__main__":
    # r-momentum and Hamiltonian: combinations; P=mom_t/b
    S=[]; T=[]
    for sd in range(4):
        h,p,e1,e2=[num(e,7) if 0 else e for e in (Ham,mom(0)/b,E1,E2)]
        # shared jets: evaluate a single tuple
        v=s.Matrix([h,p,e1,e2]); r=num2=None
        expr=s.Tuple(h,p,e1,e2,f,eta,mom(1),E3,d(f,x),d(eta,x),sig,X,tau,kap); ev=expr.doit()
        for _ in range(4): ev=ev.subs({d(A,t):At,d(B,t):Bt}).doit()
        rg=np.random.default_rng(sd); at=sorted(ev.atoms(s.Derivative),key=lambda z:-z.derivative_count)
        m1={a:s.Float(rg.uniform(.3,1.2),30) for a in at}; m2={a:s.Float(rg.uniform(.3,1.2),30) for a in (A,B,f,eta,tau,sig,X,kap)}
        w=[float(z) for z in ev.subs(m1).subs(m2)]
        h,p,e1,e2,F_,et,m_,e3,fx,ex,sg,X_,ta,ka=w; S.append([h,p,e1/F_,e2]); T.append([np.sqrt(2*F_)*m_,e3,F_*ex,et*fx,sg*fx])
    S=np.array(S);T=np.array(T)
    for j,n in ((0,'Ham'),(1,'mom_r')):
        co,res,*_=np.linalg.lstsq(S[:,2:],S[:,j],rcond=None); print(n,'= c1*E1/f + c2*E2, c =',co,'residual',np.abs(S[:,2:]@co-S[:,j]).max())
    r=T[:,0]+T[:,1]; co,*_=np.linalg.lstsq(T[:,2:],r,rcond=None); print('b*mom_x + E3 = c.(f eta_x, eta f_x, sig f_x), c =',co,'residual',np.abs(T[:,2:]@co-r).max())
    # (II) g=dx^2/F+F dphi^2, F=y/(1+a y), y=1-x^2; speed a'=1; f to leading order: (-Lap+K) f=|chi|^2
    n=4000; e=np.linspace(-1,1,n+1); c_=(e[1:]+e[:-1])/2; h=2/n
    def ops(a):
        Fe=(1-e*e)/(1+a*(1-e*e)); y=1-c_*c_; Kc=1/(1+a*y)**2+4*a*c_*c_/(1+a*y)**3
        return np.r_[Fe[1:-1]]/h**2,Fe,y,Kc
    def lam(a):
        o,Fe,y,Kc=ops(a); dg=(Fe[1:]+Fe[:-1])/h**2; w,v=sl.eigh_tridiagonal(dg,-o,select='i',select_range=(0,1)); return w[1],v[:,1]/np.sqrt(h)
    print('  a     waist   diameter  lambda   rho\'    c     rho\'/c  a*|chi|max  G=sup|du|^2/lam  minK  mu(-Lap+K)')
    for a in (0,1,3,10,30,100,300):
        L,u=lam(a); da=1e-3*(1+a); rp=((lam(a+da)[0])**-.5-(lam(a-da)[0])**-.5)/(2*da)
        o,Fe,y,Kc=ops(a); dg=(Fe[1:]+Fe[:-1])/h**2+Kc; chi2=.5*(y/(1+a*y))**2
        ab=np.zeros((3,n)); ab[0,1:]=-o; ab[1]=dg; ab[2,:-1]=-o; ff=sl.solve_banded((1,1),ab,chi2)
        du2=Fe[1:-1]*(np.diff(u)/h)**2; fe=(ff[1:]+ff[:-1])/2; cc=np.sqrt(.5*(fe*du2).sum()*h/L)
        mu=sl.eigh_tridiagonal(dg,-o,select='i',select_range=(0,0))[0][0]
        D=np.sum(h/np.sqrt((1-c_**2)/(1+a*(1-c_**2))))
        print(f"{a:4d} {2*np.pi/np.sqrt(1+a):8.4f} {D:8.3f} {L:9.5f} {rp:8.5f} {cc:8.5f} {rp/cc:7.4f} {a*np.sqrt(chi2.max()):7.4f} {du2.max()/L:8.4f} {Kc.min():9.2e} {mu:9.5f}")
        assert rp<=cc*(1+1e-3) and ff.min()>0 and mu<=L
