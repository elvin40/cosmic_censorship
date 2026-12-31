# Checks for TWIST.md. Run: ../.venv/bin/python check.py
import sympy as sp, mpmath as mp
def ricci(g,X):
    gi=g.inv(); n=len(X)
    G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
    return lambda b,d: sum(sp.diff(G[a][b][d],X[a])-sp.diff(G[a][b][a],X[d])+sum(G[a][a][e]*G[e][b][d]-G[a][d][e]*G[e][b][a] for e in range(n)) for a in range(n))
def linric(g0,h,X,eps):
    # exact inverse of the perturbed metric is truncated at O(eps): enough for the first variation
    n=len(X); gi0=g0.inv(); gi=gi0-eps*gi0*h*gi0; g=g0+eps*h; D=sp.diff
    G=[[[sum(gi[a,d]*(D(g[d,b],X[c])+D(g[d,c],X[b])-D(g[b,c],X[d])) for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
    out=sp.zeros(n)
    for b in range(n):
        for d in range(b,n):
            r=sum(D(G[a][b][d],X[a])-D(G[a][b][a],X[d])+sum(G[a][a][e]*G[e][b][d]-G[a][d][e]*G[e][b][a] for e in range(n)) for a in range(n))
            out[b,d]=out[d,b]=sp.simplify(D(r,eps).subs(eps,0))
    return out
e=sp.symbols('e'); t,x,y,z,r,th,ph=sp.symbols('t x y z r theta phi',positive=True)
# 1. Ehlers mode h=2 lam dphi A, dA=2*dlog(lam), on Schwarzschild (inhomogeneous vacuum background), X=d_phi, lam=r^2 sin^2
M=sp.symbols('M',positive=True); f=1-2*M/r; X=[t,r,th,ph]
g=sp.diag(-f,1/f,r**2,r**2*sp.sin(th)**2); lam=g[3,3]
# F=lam^{-2}*_h d(lam^2)=2 lam^{-1/2}... in the orbit metric q (h=lam q): *_h dlog lam = lam^{1/2} *_q dlog lam
q=sp.diag(-f,1/f,r**2); sq=sp.sqrt(f*(1/f)*r**2)
L=sp.log(lam); up=[sp.diff(L,X[i])/q[i,i] for i in range(3)]
F=[[sum(sp.LeviCivita(k,i,j)*up[k] for k in range(3))*sq*sp.sqrt(lam)*2 for j in range(3)] for i in range(3)]
F=[[sp.simplify(F[i][j].subs(sp.Abs(sp.sin(th)),sp.sin(th))) for j in range(3)] for i in range(3)]
print('F_trth closed:',sp.simplify(sp.diff(F[1][2],t)+sp.diff(F[2][0],r)+sp.diff(F[0][1],th))==0, 'F_t,r at axis finite:',sp.limit(F[0][1],th,0))
A=[t*0]*3; A=[0,t*F[0][1],t*F[0][2]]   # A_i=t F_ti, valid because F is static and closed with F_rth=0
assert F[1][2]==0
h=sp.zeros(4)
for i in range(3): h[i,3]=h[3,i]=lam*A[i]
print('Schwarzschild, rotational Ehlers mode: linearized Ricci =0:',linric(g,h,X,e)==sp.zeros(4))
# 2. Kasner with matter scalar (sum p=1 only): h=t^{2p1} y dx dz has delta Ric=0 (phi unchanged), rate -2p1
a,b=sp.symbols('a b'); p=[a,b,1-a-b]; Y=[t,x,y,z]
g=sp.diag(-1,*[t**(2*k) for k in p]); h=sp.zeros(4); h[1,3]=h[3,1]=t**(2*a)*y
R0=ricci(g,Y); print('delta R_ab on Einstein-scalar Kasner =0:',linric(g,h,Y,e)==sp.zeros(4),'; Ric_ij background 0:',[sp.simplify(R0(i,i)) for i in (1,2,3)])
# 3. axisymmetric: v equation and polynomial modes on (a,b,b), a+2b=1, any sign: v=t^{-4b}, rate 4b-2=-2a
rho=sp.symbols('rho',positive=True); a1=1-2*b; lam=t**(2*b)*rho**2; vol=t*rho
def box(w,u): return sp.simplify((-sp.diff(vol*w*sp.diff(u,t),t)+sp.diff(vol*w*t**(-2*b)*sp.diff(u,rho),rho)+sp.diff(vol*w*t**(-2*a1)*sp.diff(u,x),x))/vol)
print('v=t^{-4b}:',box(lam**2,t**(-4*b)),' omega=rho^4:',box(lam**-2,rho**4),' box log lam:',box(1,sp.log(lam)))
w=t**(sp.Rational(-1,3))*rho**2  # arbitrary test function: identities omega=lam^2 v and omega=lam W
V=-sp.diff(sp.log(lam),t)**2+t**(-2*b)*sp.diff(sp.log(lam),rho)**2
print('identities:',sp.simplify(box(lam**-2,lam**2*w)*lam**2/lam**2-box(lam**2,w)/lam**2),sp.simplify(lam*box(lam**-2,lam*w)-(box(1,w)-V*w)))
# quadratic modes for X=d_x: omega=y^2+c(t), rate -2p3
c=sp.Function('c'); P1,P2=sp.symbols('p1 p2'); al=2*(1-P2)
eq=lambda u: -sp.diff(t**(1-4*P1)*sp.diff(u,t),t)+t**(1-4*P1-2*P2)*sp.diff(u,y,2)
C=1/((al)*(al-4*P1)/2); print('quadratic mode:',sp.simplify(eq(y**2+C*t**al)*t**(4*P1+2*P2-1)),' rate=',sp.expand(2*P1-al),'= -2p3')
# 4. rate/flux on the vacuum Kasner circle: rate=2|p1|, (1-m)(1+p3)=(1-p3)/2, ratio 4u
u=sp.symbols('u',positive=True); Q=1+u+u*u; p3=u*(1+u)/Q; print('ratio rate/(1-m):',sp.simplify((2*u/Q)/((1-p3)/2)))
# 5. scalar Kasner (7/9,1/9,1/9): analytic cone near the ring c1=0, shear
mp.mp.dps=30; T=mp.mpf(1)
def pt(b0): # c1=b^3,|c_perp|=1, s=v^9
    c=b0**3; k=[0,b0**(mp.mpf(1)/2)*0+c**(mp.mpf(1)/6),1]
    x1=c*mp.quad(lambda v:9*v/mp.sqrt(c*c+v**12),k); xr=mp.quad(lambda v:9*v**13/mp.sqrt(c*c+v**12),k); return x1,xr
X0=pt(mp.mpf(0))[1] if False else mp.quad(lambda v:9*v**7,[0,1])
for b0 in ('0.2','0.1','0.05','0.025'):
    x1,xr=pt(mp.mpf(b0)); print('b',b0,'x1/b',mp.nstr(x1/mp.mpf(b0),10),'(R0-|xperp|)/x1^4',mp.nstr((X0-xr)/x1**4,10))
for pp,name in (((7/9,1/9,1/9),'(7,1,1)/9'),((.3,.35,.35),'(.3,.35,.35)'),((-1/3,2/3,2/3),'(-1,2,2)/3')):
    A_,B_=pp[0],pp[1]; d1=(1+B_-A_)/(1+B_); d2=1/(1+B_); m=(d1+d2)/2
    print(name,'k^2=',round(1-sum(q*q for q in pp),4),'equator m',round(m,4),'half sigma^2',round((d1-d2)**2/4,6),'NEC residual m-m^2-half sigma^2',round(m-m*m-(d1-d2)**2/4,6),'top twist rate',round(-2*A_,4),'subcritical max',round(max(pp[i]+pp[j]-pp[k] for i in range(3) for j in range(i) for k in range(3) if k not in()),4))
