"""Normalized state of the twisted plane wave as functions of eta=y/R; it solves the reduced equations; flux integrand; harmonic functions."""
import sympy as sp, numpy as np
R,y,c,om=sp.symbols('R y c omega',positive=True); eta=sp.symbols('eta',real=True)
x,z,T=sp.symbols('x z T',real=True); Y4=sp.symbols('y',real=True)
p,r=-om**2,-c*om/2
q=p*x**2+2*r*x*Y4-p*Y4**2
g=sp.Matrix([[1,0,om*Y4,0],[0,1,-om*x,0],[om*Y4,-om*x,om**2*(x**2+Y4**2)+q-c*T,-1],[0,0,-1,0]]); gi=g.inv().applyfunc(sp.simplify)
co=(x,Y4,z,T); rho=-c*T-c*om*x*Y4-2*om**2*Y4**2
gr=lambda f:sp.Matrix([sp.diff(f,v) for v in co]); ip=lambda f,h:sp.expand((gr(f).T*gi*gr(h))[0])
box=lambda f:sp.simplify(sum(sp.diff((gi*gr(f))[i],co[i]) for i in range(4)))
ryy,ryr,rrr=ip(Y4,Y4),ip(Y4,rho),ip(rho,rho); print('g^yy',ryy,' g^{y rho}',sp.factor(ryr),' g^{rho rho}+c^2 rho =',sp.simplify(rrr+c**2*rho),' box y,rho,y^2:',box(Y4),box(rho),box(Y4**2))
ryr_=sp.factor(ryr).subs(Y4,y)
gyR=ryr_/(2*R); gRR=(-c**2*R**2+16*om**4*y**2)/(4*R**2)
dR=lambda f:sp.diff(f,R)+gyR/gRR*sp.diff(f,y)
N2=-R**2/gRR; N=sp.sqrt(N2)
s=sp.sqrt(ryy-gyR**2/gRR); Yd=lambda f:N*s*sp.diff(f,y)
X=R**2+4*om**2*y**2; A=2*om*y/X; K=2*om
st=dict(zP=R*dR(sp.log(X)),zQ=X*dR(A),JP=Yd(sp.log(X)),JQ=X*Yd(A)/R,w=K**2*X*N2/R**4)
v={k:sp.simplify(f.subs(y,eta*R)) for k,f in st.items()}
for k,f in v.items(): print(k,'=',sp.factor(f))
Tt=lambda f:-R*dR(f); zP,zQ,JP,JQ,w=[st[k] for k in('zP','zQ','JP','JQ','w')]; e=zP**2+zQ**2+JP**2+JQ**2
chk=[Tt(w)-w*(2-e/2+w/2),Yd(sp.log(w))-(zP*JP+zQ*JQ),Tt(zP)-(-Yd(JP)+w/2*zP-zQ**2+JQ**2),Tt(JP)-((-1+w/2)*JP-Yd(zP)),Tt(zQ)-(-Yd(JQ)+w/2*zQ+(zP-1)*zQ-JP*JQ),Tt(JQ)-((-1+w/2)*JQ-Yd(zQ)-(zP-1)*JQ+JP*zQ)]
pt={c:1.3,om:.17,R:.4,y:.23}
print('Lemma 1 residuals (numerical point):',[float(sp.N(h.subs(pt))) for h in chk])
print('center: ',{k:sp.simplify(f.subs(eta,0)) for k,f in v.items()})
G=sp.Matrix([[ryy,gyR],[gyR,gRR]]).inv(); nul=sp.factor(sp.simplify((G[0,0]*eta**2+2*G[0,1]*eta+G[1,1]).subs(y,eta*R))); print('null invariant curves: zeros of',nul, sp.solve(sp.numer(sp.together(nul)),eta))
F=sp.lambdify((eta,c,om),[v[k] for k in('zP','zQ','JP','JQ','w')],'numpy')
def integrand(c_,om_,es):
    zP,zQ,JP,JQ,w=[np.broadcast_to(a,es.shape) for a in F(es,c_,om_)]; k=((zP-1)**2+zQ**2+JP**2+JQ**2-1+w)/4
    M=np.zeros(es.shape+(3,3)); M[...,0,0]=k;M[...,1,1]=zP/2;M[...,2,2]=1-zP/2;M[...,1,2]=M[...,2,1]=zQ/2;M[...,0,2]=M[...,2,0]=np.sqrt(w)/2
    return k+1-np.linalg.eigvalsh(M)[...,-1]-w/2,w
for om_ in(.05,.1,.2,.24,.25,.3,.5):
    em=[complex(t) for t in sp.Poly(sp.numer(sp.together(nul)).subs({c:1,om:sp.Rational(str(om_))}),eta).nroots()]; em=[t.real for t in em if abs(t.imag)<1e-12]
    if not em: print('omega',om_,'no invariant null curve'); continue
    m=min(abs(t) for t in em); es=np.linspace(-m,m,401)[1:-1]; I,w_=integrand(1.,om_,es); print('omega',om_,'null eta',em,'timelike bound',1/(4*om_**2),'w0',16*om_**2,'min/max of kappa-lmax-w/2',I.min(),I.max(),'max w',w_.max())
B=sp.symbols('B'); S=rho+B*Y4**2; m_=sp.symbols('m'); ex=sp.Poly(sp.expand(ip(S,S)-m_*S),x,Y4,T); sol=sp.solve(ex.coeffs(),[B,m_],dict=True); print('s=rho+B y^2:',sol,' box s=',[sp.simplify(box(S).subs(k)) for k in sol])
