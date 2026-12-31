"""Symbolic proof of the resonance formula: D1=D2=1, p1+=1, p2+=k=s^2, relative azimuth w=e^{i f}."""
import sympy as sp
s,w=sp.symbols('s w',nonzero=True); I=sp.I
eta=sp.diag(-1,1,1,1); L=sp.Matrix([1,0,0,1])
def wv(t,c,S,sg):          # p+=t^2, D=1; half-angle: rho=(t^2+1)/2,u=(t^2-1)/(t^2+1), sin=2t/(t^2+1)
    r=(t**2+1)/2;u=(t**2-1)/(t**2+1);sn=2*t/(t**2+1)
    p=sg*sp.Matrix([-r,r*sn*c,r*sn*S,r*u]); et=sp.Matrix([0,u*c,u*S,-sn]); ep=sp.Matrix([0,-S,c,0])
    return p,et,ep
c=(w+1/w)/2;S=(w-1/w)/(2*I)
p,e1,f1=wv(sp.Integer(1),sp.Integer(1),sp.Integer(0),1); q,e2,f2=wv(s,c,S,-1)
def pol(e,f,h): m=e+I*h*f; return m*m.T      # helicity h: A+ + i h Ax
simp=lambda M:M.applyfunc(sp.cancel)
def Q(p,A,q,B):
    Au=eta*A*eta; tr=sum(Au[i,j]*B[i,j] for i in range(4) for j in range(4)); qAq=(q.T*Au*q)[0]
    v=(q.T*Au*B).T; pq=(p.T*eta*q)[0]
    t=-sp.Rational(1,2)*tr*p*q.T-tr*q*q.T-qAq*B+v*q.T+q*v.T-pq*(A*eta*B).T+((A*eta*q)*(p.T*eta*B)).T
    return t
def C(A,B):
    R=(Q(p,A,q,B)+Q(q,B,p,A))/2; R=simp((R+R.T)/2); H=simp(-R/(p.T*eta*q)[0]); k=p+q
    def dx(p,A):
        a=I*(p.T*L)[0]; acc=-eta*(I*(p.T*L)[0]*A*L-I*p*(L.T*A*L)[0]/2); return acc/a**2,acc/a
    x1,v1=dx(p,A);x2,v2=dx(q,B); LL=lambda M:(L.T*M*L)[0]
    r=I*k[0]*LL(H)/2+((I*(q.T*x1)[0])*I*q[0]*LL(B)+(I*(p.T*x2)[0])*I*p[0]*LL(A))/2+I*q[0]*(L.T*B*v1)[0]+I*p[0]*(L.T*A*v2)[0]
    return sp.factor(sp.cancel(sp.together(-r)))
for h1 in(1,-1):
    for h2 in(1,-1):
        val=C(pol(e1,f1,h1),pol(e2,f2,h2)); z=w/s
        P=(1-1/s**2)/((1-w/s)*(1-1/(w*s)))
        tgt=0 if h1==h2 else -I*w**(-2*h1)*P
        print(h1,h2,val,"| difference from formula:",sp.simplify(val-tgt))
