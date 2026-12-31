"""Kasner (-1,2,2)/3: canonical energy of smooth physical modes on the past-cone cross-section; identity t dE/dt = flux = (2-l1-l2)E."""
import sympy as sp, numpy as np
from scipy.integrate import quad
t,x,y,z=co=sp.symbols('t x y z',positive=True); N=range(4); q=sp.Rational
P=[q(-1,3),q(2,3),q(2,3)]
g=sp.diag(-1,*[t**(2*p) for p in P]); gi=g.inv()
Ga=[[[sum(gi[a,d]*(sp.diff(g[d,b],co[c])+sp.diff(g[d,c],co[b])-sp.diff(g[b,c],co[d])) for d in N)/2 for c in N] for b in N] for a in N]
cov=lambda H:[[[sp.diff(H[a,b],co[c])-sum(Ga[e][c][a]*H[e,b]+Ga[e][c][b]*H[a,e] for e in N) for b in N] for a in N] for c in N]
K=[t]+[(1-p)*v for p,v in zip(P,(x,y,z))]
def Lie(H): return sp.Matrix(4,4,lambda a,b:sp.expand(sum(K[c]*sp.diff(H[a,b],co[c]) for c in N)+H[a,b]*(sp.diff(K[a],co[a])+sp.diff(K[b],co[b]))))
def wald(H1,H2):
    D1,D2=cov(H1),cov(H2); G=lambda i:gi[i,i]; out=[]
    def half(H,DK,a):
        tr=sum(G(i)*H[i,i] for i in N)
        v=sum(G(a)*G(b)*G(d)*H[b,d]*DK[d][a][b] for b in N for d in N)-q(1,2)*sum(G(a)*G(b)*G(c)*H[b,c]*DK[a][b][c] for b in N for c in N)
        v+=-q(1,2)*sum(G(a)*G(c)*G(e)*H[a,c]*DK[c][e][e] for c in N for e in N)-q(1,2)*tr*sum(G(a)*G(f)*DK[f][a][f] for f in N)+q(1,2)*tr*sum(G(a)*G(e)*DK[a][e][e] for e in N)
        return v
    return [sp.expand(sp.simplify(t*(half(H2,D1,a)-half(H1,D2,a)))) for a in N]  # sqrt(-g)=t
def linric(H):
    D=cov(H)
    # delta Gamma^c_ab, then delta R_ab = D_c dG^c_ab - D_b dG^c_ac
    dG=[[[sp.expand(gi[c,c]*(D[a][b][c]+D[b][a][c]-D[c][a][b])/2) for b in N] for a in N] for c in N]
    def D3(e,c,a,b):
        S=dG; return sp.diff(S[c][a][b],co[e])+sum(Ga[c][e][m]*S[m][a][b]-Ga[m][e][a]*S[c][m][b]-Ga[m][e][b]*S[c][a][m] for m in N)
    return sp.Matrix(4,4,lambda a,b:sp.simplify(sum(D3(c,c,a,b)-D3(b,c,a,c) for c in N)))
def twist(psi):
    H=sp.zeros(4); H[1,2]=H[2,1]=sp.expand(t**q(-2,3)*sp.diff(psi,z)); H[1,3]=H[3,1]=sp.expand(-t**q(-2,3)*sp.diff(psi,y)); return H
r2=y**2+z**2
h1=twist(r2); h0=twist(r2**2-18*t**q(2,3)*r2)
def tt(phi): 
    H=sp.zeros(4); H[2,2]=sp.expand(t**q(4,3)*phi); H[3,3]=-H[2,2]; return H
def tx(phi):
    H=sp.zeros(4); H[2,3]=H[3,2]=sp.expand(t**q(4,3)*phi); return H
f1,f3=x,x**3+q(27,16)*t**q(8,3)*x       # tentative; coefficient solved below
c=sp.symbols('c'); f3=x**3+c*t**q(8,3)*x
eq=sp.simplify(sp.diff(t*sp.diff(f3,t),t)/t-t**q(2,3)*sp.diff(f3,x,2)); f3=f3.subs(c,sp.solve(eq,c)[0]); print('scalar mode f3 =',f3)
# cone section at t=1
def cone(al,T=1.):
    c1,c2=np.cos(al),np.sin(al)
    # s=w^3 : ds=3w^2dw ; |c|_s^2 = c1^2 w^2 + c2^2 w^-4
    I1=quad(lambda w:3*w**2*c1*w**2/np.sqrt(c1**2*w**2+c2**2*w**-4) if w>0 else 0,0,T**(1/3),epsabs=1e-12,epsrel=1e-12)[0]
    I2=quad(lambda w:3*w**2*c2*w**-4/np.sqrt(c1**2*w**2+c2**2*w**-4) if w>0 else 0,0,T**(1/3),epsabs=1e-12,epsrel=1e-12)[0]
    return I1,I2
n=1500; al=np.linspace(0,np.pi/2,n+1)**1; al=np.pi/2*(np.linspace(0,1,n+1))**3
pts=np.array([cone(a) for a in al]); X1,RH=pts[:,0],pts[:,1]
gx,gw=np.polynomial.legendre.leggauss(12)
def disc(F,xx,rr): # integral over angles in y-z plane of F at (x,rho)
    th=np.linspace(0,2*np.pi,17)[:-1]; return sum(F(1.,xx,rr*np.cos(k)+0j,rr*np.sin(k)+0j).real if False else F(1.,xx,rr*np.cos(k),rr*np.sin(k)) for k in th)*2*np.pi/16
def test(name,A,B,l1,l2):
    J=wald(A,B); div=sp.simplify(sum(sp.diff(J[a],co[a]) for a in N))
    sc=sp.simplify(sum(K[a]*sp.diff(J[0],co[a]) for a in N)+J[0]*sum(sp.diff(K[a],co[a]) for a in (1,2,3))-(2-l1-l2)*J[0])
    F=[sp.lambdify(co,j,'numpy') for j in J]; Kf=[sp.lambdify(co,k,'numpy') for k in K]
    # volume: x from -X to X at each rho (profile x(rho)); param by alpha
    vol=0;sur=0
    for i in range(n):
        for gxx,gww in zip(gx[:],gw):
            s=(gxx+1)/2; R_=RH[i]+(RH[i+1]-RH[i])*s; Xp=X1[i]+(X1[i+1]-X1[i])*s; dR=(RH[i+1]-RH[i])*gww/2; dX=(X1[i+1]-X1[i])*gww/2
            if i%1==0 and gxx==gx[0]: pass
            # surface normal flux of V^i=J^t K^i-J^i K^t, upper half and lower half
            for sg in (1,-1):
                Vx=lambda *a:F[0](*a)*Kf[1](*a)-F[1](*a)*1.; Vr=lambda tt,xx,yy,zz:(F[0](tt,xx,yy,zz)*Kf[2](tt,xx,yy,zz)-F[2](tt,xx,yy,zz))*yy/R_+(F[0](tt,xx,yy,zz)*Kf[3](tt,xx,yy,zz)-F[3](tt,xx,yy,zz))*zz/R_
                sur+=R_*(sg*disc(Vx,sg*Xp,R_)*dR-disc(Vr,sg*Xp,R_)*dX) if False else R_*(sg*disc(Vx,sg*Xp,R_)*abs(dR)+disc(Vr,sg*Xp,R_)*abs(dX))
            for u,wu in zip(gx,gw): vol+=wu*Xp*R_*abs(dR)*disc(F[0],u*Xp,R_)
    print(f'{name}: div={div} scaling residual={sc}; omega={vol:.8f}; boundary/(2-l1-l2)={sur/(2-l1-l2):.8f}'); return vol
if __name__=='__main__':
    for nm,H in (('h1',h1),('h0',h0),('tt x',tt(x)),('tt f3',tt(f3)),('tx f3',tx(f3))):
        print(nm,'lin.Ricci zero:',linric(H)==sp.zeros(4),' L_K h / h:',{sp.simplify(Lie(H)[i,j]/H[i,j]) for i in N for j in N if H[i,j]!=0})
    print('W[h1,L_K h1]=',wald(h1,Lie(h1)))
    print('cone: pole',X1[0],'equator',RH[-1]); n0=n
    # coarser quadrature grid for speed
    idx=np.linspace(0,n,61).astype(int); X1,RH=X1[idx],RH[idx]; n=60
    w=test('twist rates 2/3,0',h1,h0,q(2,3),0)
    print(' E[h1+c h0]=(2/3)c*omega =',2/3*w,'* c (both signs); rescaled energy obeys dE/ds=2E-F with F/E =',4/3)
    a=test('plus polarization, rates -4/3,-4',tt(x),tt(f3),q(-4,3),-4); b=test('cross polarization',tx(x),tx(f3),q(-4,3),-4)
    print(' equal for both polarizations:',a,b); print(' mixed pairing + with x:',wald(tt(x),tx(f3)))
