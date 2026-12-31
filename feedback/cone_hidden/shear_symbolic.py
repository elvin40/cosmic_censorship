"""Check of the shear transport equation on N for gamma round, Y=w(th)d_phi, against the Ricci tensor.
Claim (frame components p=chihat_thth, q=chihat_thph, L with g(K,L)=2, m=sin(th)w', x=m^2/4):
  m q - x p = S_p,  -m p - x q = S_q,  S = tracefree(2 D zeta + 2 zeta zeta) - theta h/2, h_thph=m/2."""
import sympy as sp
T,r,th,ph=X=sp.symbols('T r theta phi'); s=sp.sin(th); D=sp.diff; R4=range(4)
w=sp.Function('w')(th)
q0,h1,h2,a,b,c=[sp.Function(n)(th) for n in('q0','h1','h2','a','b','c')]
G=sp.Matrix([[1+r*a,r*b],[r*b,s**2+r*c]]); Y=sp.Matrix([0,w])
g=sp.zeros(4); g[0,1]=g[1,0]=-1; g[0,0]=2*r*q0+(Y.T*G*Y)[0]; GY=G*Y
for i in range(2):
    g[0,2+i]=g[2+i,0]=r*[h1,h2][i]-GY[i]
    for j in range(2): g[2+i,2+j]=G[i,j]
g=sp.exp(-2*T)*g; gi=g.inv().applyfunc(sp.together)
Gam=[[[sum(gi[l,k]*(D(g[k,i],X[j])+D(g[k,j],X[i])-D(g[i,j],X[k])) for k in R4)/2 for j in R4] for i in R4] for l in R4]
z=lambda e: e.subs(r,0)
G0=[[[z(Gam[l][i][j]) for j in R4] for i in R4] for l in R4]
def dG(l,i,j,k): return z(D(Gam[l][i][j],X[k]))
def Ric(i,j): return sum(dG(l,i,j,l)-dG(l,i,l,j) for l in R4)+sum(G0[l][l][k]*G0[k][i][j]-G0[l][j][k]*G0[k][i][l] for l in R4 for k in R4)
R22,R23,R33=[sp.simplify(Ric(*ij)) for ij in((2,2),(2,3),(3,3))]
m=s*D(w,th); x=m**2/4
zp=D(s**3*D(w,th),th)/s/4/s            # frame component zeta_phihat
zt=D(w,th)*zp*s/2+D(x,th)/2
ka=-(1+x)
theta=2*(1-D(s*zt,th)/s-zt**2-zp**2)/(1+x)
P,Q=sp.symbols('P Q')
# data values: q0 from Raychaudhuri, h_A from torsion (values of cone_data.py): g_rA-type term h_A=2 zeta_A up to sign, found by solving
W=sp.cos(th)+sp.Rational(3,10)*sp.cos(th)**2-sp.Rational(1,5)*sp.cos(th)**3
def ev(e,sub,v): 
    e=e.subs(sub).doit().subs(w,W).doit(); return sp.N(e.subs(th,v),30)
trv=sp.Function('trv')(th)
for eps in (sp.Rational(3,10),sp.Rational(17,10)):
  Wd=eps*W
  f=lambda e: e.subs(w,Wd).doit()
  m_,x_,zp_,zt_,th_=map(f,(m,x,zp,zt,theta))
  Sp=D(zt_,th)-sp.cos(th)/s*zt_+zt_**2-zp_**2
  Sq=D(zp_,th)-sp.cos(th)/s*zp_+2*zt_*zp_-th_*m_/4
  p_=(-x_*Sp-m_*Sq)/(m_**2+x_**2); q_=(m_*Sp-x_*Sq)/(m_**2+x_**2)
  # L=2 d_r: chi_AB=d_r G_AB
  aa=th_/2+p_; cc=(th_/2-p_)*s**2; bb=q_*s
  for sg in(1,):
   for q1 in (1-x_-2*zp_*s*Wd,):
    sub={a:aa,b:bb,c:cc,h1:0,h2:0,q0:q1}
    v=sp.Rational(11,10)
    # solve h1,h2 from Ric(Lb,A)=0 numerically: treat as functions h_A=2 sg zeta_A + correction 0
    sub[h1]=2*sg*zt_; sub[h2]=2*sg*zp_*s
    vals=[]
    for e in (R22,R23,R33):
        ee=e.subs(sub).doit().subs(w,Wd).doit(); vals.append(sp.N(ee.subs(th,v),20))
    print('eps',eps,'Ric_AB on N at theta=1.1:',vals)
