"""Checks for GOWDY_TOPOLOGIES.md. Run: feedback/.venv/bin/python feedback/gowdy_topologies/check.py"""
import sympy as sp, mpmath as mp
t,h,x,y=sp.symbols('t theta x y',positive=True); X=[t,h,x,y]
def ricci(g):
    gi=g.inv()
    G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
    return {(b,c):sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(4)) for a in range(4)) for b in range(4) for c in range(b,4)}
# 1. vacuum: wave equation + (C+-): A_s R_s = R_ss/2 + R U_s^2, s = theta +- t
U=sp.Function('U')(t,h); A=sp.Function('A')(t,h); R=sp.sin(t)*sp.sin(h)
g=sp.diag(-sp.exp(2*A-2*U),sp.exp(2*A-2*U),sp.exp(2*U),R**2*sp.exp(-2*U))
dp=lambda f:sp.diff(f,h)+sp.diff(f,t)
dm=lambda f:sp.diff(f,h)-sp.diff(f,t)
Ut,Uh=sp.diff(U,t),sp.diff(U,h)
Utt=(sp.diff(R*Uh,h)-sp.diff(R,t)*Ut)/R
Ap=(dp(dp(R))/2+R*(Uh+Ut)**2)/dp(R); Am=(dm(dm(R))/2+R*(Uh-Ut)**2)/dm(R)
At,Ah=(Ap-Am)/2,(Ap+Am)/2
w=lambda e:e.subs(sp.diff(U,t,2),Utt)
second={sp.diff(A,t,2):w(sp.diff(At,t)),sp.diff(A,h,2):sp.diff(Ah,h),sp.diff(A,t,h):sp.diff(At,h)}
import random; random.seed(1)
def red(e):
    e=w(e.subs(second)).subs({sp.diff(A,t):At,sp.diff(A,h):Ah}); e=w(e)
    v={sp.diff(U,t,h):.37,sp.diff(U,h,2):-.81}; e=e.subs(v).subs({Ut:.7,Uh:-.45}).subs({U:.3,A:.2,t:.6,h:1.3})
    return float(e)
r=ricci(g); m=max(abs(red(e)) for e in r.values()); print("1. max |Ricci| at a generic point:",m); assert m<1e-10
integ=sp.diff(At,h)-w(sp.diff(Ah,t)); e=w(integ).subs({sp.diff(U,t,h):.37,sp.diff(U,h,2):-.81}).subs({Ut:.7,Uh:-.45}).subs({t:.6,h:1.3}); print("   integrability:",float(e)); assert abs(e)<1e-10
# 2. exact solutions on S^2xS^1: U = sum (a_l P_l(cos t)+b_l Q_l(cos t)) P_l(cos th)
mp.mp.dps=20; _q=mp.quad; quad=lambda f,p:_q(f,p,method='gauss-legendre',maxdegree=5)
P=lambda l,c:mp.legendre(l,c)
def Q(l,c):
    q0=mp.log((1+c)/(1-c))/2; q=[q0,c*q0-1]
    for k in range(1,l): q.append(((2*k+1)*c*q[k]-k*q[k-1])/(k+1))
    return q[l]
def dP(l,c): return l*(l+1)*c**(l+1)/2 if abs(c)==1 else 0 if l==0 else l*(P(l-1,c)-c*P(l,c))/(1-c*c)
def dQ(l,c): return 1/(1-c*c) if l==0 else l*(Q(l-1,c)-c*Q(l,c))/(1-c*c)
def H(l): return mp.harmonic(l)
def U_(a,b,T,th,d=0):
    c,z=mp.cos(T),mp.cos(th); n=range(len(a))
    if d==0: return sum((a[l]*P(l,c)+b[l]*Q(l,c))*P(l,z) for l in n)
    if d==1: return sum(-mp.sin(T)*(a[l]*dP(l,c)+b[l]*dQ(l,c))*P(l,z) for l in n)
    return sum((a[l]*P(l,c)+b[l]*Q(l,c))*(-mp.sin(th))*dP(l,z) for l in n)
def coef(a,b,shift=0):   # p (coefficient of ln sin t) and mu
    p=lambda th:-sum(b[l]*P(l,mp.cos(th)) for l in range(len(a)))
    mu=lambda th:sum((a[l]+b[l]*(mp.log(2)-H(l)))*P(l,mp.cos(th)) for l in range(len(a)))
    return p,mu
def Ath(Ut,Uh,T,th):
    s,c=mp.sin,mp.cos; R=s(T)*s(th)
    return ((c(T+th)+R*(Uh+Ut)**2)/s(T+th)+(-c(T-th)+R*(Uh-Ut)**2)/s(T-th))/2
def pieces(f,T): return quad(f,[0,T/2,T,2*T,1.5,mp.pi-2*T,mp.pi-T,mp.pi-T/2,mp.pi]) if T<.5 else quad(f,[0,T,mp.pi-T,mp.pi])
def D2(a,b,T): return pieces(lambda th:Ath(U_(a,b,T,th,1),U_(a,b,T,th,2),T,th),T)
def F2(a,b):
    p,mu=coef(a,b); return quad(lambda th:2*p(th)*mp.diff(mu,th)+(1-p(th)**2)*mp.cot(th),[1e-9,1,2,mp.pi-1e-9])
a=[mp.mpf(1)/5,mp.mpf(3)/10,-mp.mpf(1)/4,mp.mpf(1)/10]; b=[-mp.mpf(3)/10,-mp.mpf(1)/5,-mp.mpf(7)/10,mp.mpf(1)/5]   # p(0)=1,p(pi)=1
p,mu=coef(a,b); print("2. S2xS1: p(0),p(pi) =",p(0),p(mp.pi))
vals=[D2(a,b,mp.mpf(T)) for T in ('1.1','0.6','0.1')]; f=F2(a,b)
print("   int A_theta at t=1.1,.6,.1:",[mp.nstr(v,12) for v in vals]," F(p,mu) =",mp.nstr(f,10)); assert max(abs(v-f) for v in vals)<1e-6
T=mp.mpf('1e-4'); print("   (U-p ln sin t-mu)/(t^2|ln t|):",[mp.nstr((U_(a,b,T,q)-p(q)*mp.log(mp.sin(T))-mu(q))/(T*T*abs(mp.log(T))),4) for q in (0,.5,1.5)])
T=mp.mpf('1e-4'); q=.8; print("   other end: U - (-p(pi-theta)) ln sin t bounded, two times:",[mp.nstr(U_(a,b,mp.pi-T,q)+p(mp.pi-q)*mp.log(mp.sin(T)),8) for T in (mp.mpf('1e-3'),mp.mpf('1e-5'))])
# axis wedge: A - ln sin t at theta = 3t, integrated from the axis
for T in (mp.mpf('.05'),mp.mpf('.005')):
    I=quad(lambda th:Ath(U_(a,b,T,th,1),U_(a,b,T,th,2),T,th),[0,T,3*T]); print("   wedge: (A(t,3t)-ln sin t)/(t^2|ln t|) at t=%s:"%T,mp.nstr(I/(T*T*abs(mp.log(T))),5))
# 3. S^3: P = X - ln tan(theta/2); B = A - (P+ln R)/2; regular iff defect = 0
def D3(a,b,T):
    def f(th):
        Ut=(U_(a,b,T,th,1)+mp.cot(T))/2; Uh=(U_(a,b,T,th,2)-1/mp.sin(th)+mp.cot(th))/2
        return Ath(Ut,Uh,T,th)-Uh
    return pieces(f,T)-(U_(a,b,T,0)+U_(a,b,T,mp.pi))/2
def F3(a,b):
    l,s=coef(a,b); f=lambda th:l(th)*mp.diff(s,th)/2+((3-l(th)**2)*mp.cos(th)-2*l(th))/(4*mp.sin(th))
    return quad(f,[1e-9,1,2,mp.pi-1e-9])-(s(0)+s(mp.pi))/2
for b in ([mp.mpf(1)/2,-1,-mp.mpf(1)/2],[mp.mpf(3)/2,mp.mpf(1),mp.mpf(1)/2],[mp.mpf(1)/2,mp.mpf(3),-mp.mpf(1)/2],[-mp.mpf(3)/2,mp.mpf(1),-mp.mpf(1)/2]):
    a=[mp.mpf(1)/5,mp.mpf(3)/10,-mp.mpf(1)/4]; l,_=coef(a,b); v=[D3(a,b,mp.mpf(T)) for T in ('1.1','0.1')]; f=F3(a,b)
    print("3. S3: lambda(0),lambda(pi) =",mp.nstr(l(0),3),mp.nstr(l(mp.pi),3)," defect at t=1.1,.1:",[mp.nstr(z,10) for z in v]," F3 =",mp.nstr(f,10)); assert max(abs(z-f) for z in v)<1e-6
