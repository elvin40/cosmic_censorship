"""Symbolic checks for REVIEW_LEAN_GOWDY_NP.md. Small, one process."""
import sympy as sp
t,h,x,y,T=sp.symbols('t theta x y tau',positive=True)
# --- 1. Ricci of the Lean metric: t^{-1/2} e^{-l/2}(-dt^2+dh^2)+t(e^P(dx+Q dy)^2+e^{-P}dy^2)
P,Q,l=[sp.Function(n)(t,h) for n in 'PQl']
def ricci(s):
    X=[t,h,x,y]; F=sp.exp(s*l/2)/sp.sqrt(t)
    g=sp.Matrix([[-F,0,0,0],[0,F,0,0],[0,0,t*sp.exp(P),t*sp.exp(P)*Q],[0,0,t*sp.exp(P)*Q,t*(sp.exp(P)*Q**2+sp.exp(-P))]])
    gi=sp.zeros(4); gi[0,0]=-1/F; gi[1,1]=1/F
    gi[2,2]=(sp.exp(P)*Q**2+sp.exp(-P))/t; gi[2,3]=gi[3,2]=-sp.exp(P)*Q/t; gi[3,3]=sp.exp(P)/t
    assert sp.simplify(g*gi)==sp.eye(4)
    G=[[[sp.expand(sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2) for c in range(4)] for b in range(4)] for a in range(4)]
    return sp.Matrix(4,4,lambda b,c: sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(4)) for a in range(4)))
# t-form of (2)-(5): d/dtau=-t d/dt
E2=t**2*P.diff(t,2)+t*P.diff(t)-t**2*P.diff(h,2)-sp.exp(2*P)*t**2*(Q.diff(t)**2-Q.diff(h)**2)
E3=t**2*Q.diff(t,2)+t*Q.diff(t)-t**2*Q.diff(h,2)+2*t**2*(P.diff(t)*Q.diff(t)-P.diff(h)*Q.diff(h))
Ptt=sp.solve(E2,P.diff(t,2))[0]; Qtt=sp.solve(E3,Q.diff(t,2))[0]
lt=-t*(P.diff(t)**2+P.diff(h)**2+sp.exp(2*P)*(Q.diff(t)**2+Q.diff(h)**2))
lh=-2*t*(P.diff(h)*P.diff(t)+sp.exp(2*P)*Q.diff(h)*Q.diff(t))
def red(e,wave=True):
    sub2={l.diff(t,2):lt.diff(t),l.diff(h,2):lh.diff(h),l.diff(t,h):lt.diff(h)}
    e=e.subs(sub2).subs({l.diff(t):lt,l.diff(h):lh})
    if wave: e=e.subs({P.diff(t,2):Ptt,Q.diff(t,2):Qtt})
    return sp.simplify(sp.expand(e))
for s in (-1,1):
    R=ricci(s); print('metric exp(%+d l/2): nonzero Ricci components with (2)-(5):'%s,[(i,j,red(R[i,j])) for i in range(4) for j in range(i,4) if red(R[i,j])!=0])
# integrability of (4),(5): what they imply about (2),(3)
c=sp.simplify(sp.expand(lt.diff(h)-lh.diff(t)-(2/t)*(P.diff(h)*E2+sp.exp(2*P)*Q.diff(h)*E3)))
print('d_h l_t - d_t l_h = (2/t)(P_h E2 + e^{2P} Q_h E3):',c==0)
# --- 2. GE is integrable and solves the system; derivative in e12'
p,q=[sp.Function(n)(T,h) for n in 'pq']
W2=lambda p,q:p.diff(T,2)-sp.exp(-2*T)*p.diff(h,2)-sp.exp(2*p)*(q.diff(T)**2-sp.exp(-2*T)*q.diff(h)**2)
W3=lambda p,q:q.diff(T,2)-sp.exp(-2*T)*q.diff(h,2)+2*(p.diff(T)*q.diff(T)-sp.exp(-2*T)*p.diff(h)*q.diff(h))
Q1T=-sp.exp(2*(p-T))*q.diff(h); Q1h=-sp.exp(2*p)*q.diff(T)
print('GE integrable iff (3):',sp.simplify(Q1T.diff(h)-Q1h.diff(T)-sp.exp(2*p)*W3(p,q))==0)
B,v,ph,q0,r=[sp.Function(n)(*a) for n,a in (('B',(T,h)),('v',(h,)),('phi',(h,)),('q0',(h,)),('r',(h,)))]
pp=v*T+ph
lhs=(sp.exp(2*pp)*(B-q0)+r/(2*v)).diff(h)
rhs=sp.exp(2*pp)*(2*pp.diff(h)*(B-q0)+B.diff(h)-q0.diff(h))+(r.diff(h)*v-r*v.diff(h))/(2*v**2)
print("e12' = d/dtheta e12:",sp.simplify(lhs-rhs)==0)
# --- 3. the explicit true spike: A=tau/2-ln(1+e^-tau), B=theta; Q=-theta^2 A_tau+e^{-2tau}/2, P=tau-A-ln(theta^2+e^{-2A})
A=T/2-sp.log(1+sp.exp(-T)); Bx=h
print('(A,B) solves (2),(3):',sp.simplify(W2(A+0*h,Bx))==0,sp.simplify(W3(A+0*h,Bx))==0)
Px=T-A-sp.log(h**2+sp.exp(-2*A)); Qx=-h**2*A.diff(T)+sp.exp(-2*T)/2
f2=sp.lambdify((T,h),W2(Px,Qx),'mpmath'); f3=sp.lambdify((T,h),W3(Px,Qx),'mpmath')
import mpmath as mp; mp.mp.dps=60
print('(P,Q) residuals of (2),(3):',[mp.nstr(max(abs(f2(a,b)),abs(f3(a,b))),3) for a,b in ((mp.mpf(1),mp.mpf(1)/3),(mp.mpf(4),mp.mpf(1)/50))])
K=sp.lambdify((T,h),Px.diff(T)**2+sp.exp(2*Px)*Qx.diff(T)**2,'mpmath'); V=sp.lambdify((T,h),sp.exp(-2*T)*(Px.diff(h)**2+sp.exp(2*Px)*Qx.diff(h)**2),'mpmath')
print('tau | sqrtK, pot at theta=0, t, 4t | pot*e^{tau} at 4t | sqrtK, pot at t^(1/2), 0.05')
for tau in (5,10,20,40):
    e=mp.exp(-tau); row=lambda b:(mp.nstr(mp.sqrt(K(tau,b)),6),mp.nstr(V(tau,b),4))
    print(tau,row(mp.mpf(0)),row(e),row(4*e),mp.nstr(V(tau,4*e)*mp.exp(tau),6),row(mp.sqrt(e)),row(mp.mpf('0.05')))
# --- 4. charge of GE(Inv(A,B)): e^{2P1}Q1_tau in terms of (A,B)
a,b=[sp.Function(n)(T,h) for n in 'ab']
P1=a+sp.log(b**2+sp.exp(-2*a)); Q1=b/(b**2+sp.exp(-2*a))
print('e^{2P1}Q1_tau = 2 b a_tau + b_tau - e^{2a} b^2 b_tau:',sp.simplify(sp.expand(sp.exp(2*P1)*Q1.diff(T)-(2*b*a.diff(T)+b.diff(T)-sp.exp(2*a)*b**2*b.diff(T))))==0)
# period of Q for v=1/2, phi=r=0, q=sin(theta): integral of 2 q v - q^2 r
print('period of Q for q=sin, v=1/2, r=0:',sp.integrate(sp.sin(h),(h,0,2*sp.pi)))
