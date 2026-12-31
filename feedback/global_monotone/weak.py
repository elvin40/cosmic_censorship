"""Weak field, exact. K2(V;h) at arrival, p = phi_v on the first cone. Claim (V=1):
 K2 = p(V)^2 V^2/2 + int_0^V [ p^2 w^3/(V(V-w)) - p P w^2/(V-w)^2 ] dw,  P = int_w^V p.
 The second part is the cross term - iint_{a<b} p(a)p(b) a^2/(V-a)^2: negative for equal signs.
Check against K2 = int_0^V (V-t)^-2 int_t^V theta_t^2 dw dt, polynomials, rational."""
import sympy as S
w,t,x,a,b=S.symbols('w t x a b',positive=True)
def K2def(p):
    ph=S.integrate(p.subs(w,x),(x,0,w));f=S.expand(ph+w*p)
    F=S.integrate(f.subs(w,x),(x,t,w));th=S.cancel(f-S.cancel(F/(w-t)))
    I=S.integrate(S.expand(th**2),(w,t,1));return S.integrate(S.cancel(I/(1-t)**2),(t,0,1))
def K2ker(p):
    P=S.integrate(p.subs(w,x),(x,w,1))
    return p.subs(w,1)**2/S.Integer(2)+S.integrate(S.apart(S.cancel(p**2*w**3/(1-w)-p*P*w**2/(1-w)**2),w),(w,0,1))
for p in (S.Integer(1)+0*w,w,1-w,1-3*w+w**2,w*(1-w)*(2-5*w)):
    A,B=S.simplify(K2def(p)),S.simplify(K2ker(p));print(p,A,B);assert S.simplify(A-B)==0
# explicit C^1 pulses: p_i = (w-l)^2(r-w)^2 *norm on disjoint intervals; bilinear form
def pulse(l,r): return 30*(w-l)**2*(r-w)**2/(r-l)**5,l,r      # unit mass
def cross(A,B):                                              # A inside B: -(int p_a a^2/(1-a)^2)(int p_b)/... bilinear form B(f,g)= half of cross
    return -S.Rational(1,2)*S.integrate(S.apart(A[0]*w**2/(1-w)**2,w),(w,A[1],A[2]))
def diag(A):
    P=S.integrate(A[0].subs(w,x),(x,w,A[2]));return S.integrate(S.apart(S.cancel(A[0]**2*w**3/(1-w)-A[0]*P*w**2/(1-w)**2),w),(w,A[1],A[2]))
R=S.Rational;J=[pulse(R(1,10),R(3,10)),pulse(R(4,10),R(6,10)),pulse(R(7,10),R(9,10))]
G=S.zeros(3)
for i in range(3):
    G[i,i]=diag(J[i])
    for j in range(i+1,3): G[i,j]=G[j,i]=cross(J[i],J[j])
print('Gram matrix of three unit pulses (float):');print(G.evalf(8))
assert all(G[i,j]<0 for i in range(3) for j in range(3) if i!=j)
print('K2(outer)=%.6f, K2(outer+e*inner)-K2(outer) at e=0.2: %.6f'%(G[1,1],2*.2*G[0,1]+.04*G[0,0]))
print('K2(middle)=%.6f, with inner e=.02: change %.3e'%(G[1,1],2*.02*G[0,1]+.0004*G[0,0]))
