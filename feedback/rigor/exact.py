"""Exact evaluation of S Omega^+(mu,w) for dyadic coefficients, in integer arithmetic (FLINT). Rigorous: the only rounding is the upward rounding of the final norms.
A field is a pair (R,I) of object arrays (M,N) of Python integers, with one common factor 2^-e for all fields and for mu."""
from rt import *
from fractions import Fraction as Fr
import flint
def to_int(C,mu,e):
    """round to multiples of 2^-e : exact conversion of floats (or pass integers from refine.py)"""
    q=lambda x:int(round(Fr(float(x))*2**e)); f=np.vectorize(q,otypes=[object]); return [(f(c.real),f(c.imag)) for c in C],q(mu)
def full(X,sgn):
    """coefficients on m in (-M,M), n in (-N,N) , with v_{-m}=conj"""
    M,N=X.shape; Y=np.concatenate([X[:,:0:-1],X],1); return np.concatenate([sgn*Y[:0:-1],Y],0)
def poly(X,W): return flint.fmpz_poly([int(v) for r in X for v in (*r,*([0]*(W-len(r))))])
class Z:
    """real function as a pair of Kronecker polynomials"""
    def __init__(z,p=None,q=None): z.p,z.q=p,q
    def __add__(a,b): return Z(a.p+b.p,a.q+b.q)
    def __sub__(a,b): return Z(a.p-b.p,a.q-b.q)
    def __mul__(a,b):
        if isinstance(b,int): return Z(a.p*b,a.q*b)
        k=(a.p+a.q)*(b.p+b.q); r=a.p*b.p; i=a.q*b.q; return Z(r-i,k-r-i)
def lift(X,M,N): W=4*N; return Z(poly(full(X[0],1),W),poly(full(X[1],-1),W))
def drop(z,M,N,MM,NN):
    """coefficients m in [0,MM), n in [0,NN) of a product of two fields of size (M,N)"""
    W=4*N; o=[]
    for p in (z.p,z.q):
        a=np.zeros((MM,NN),object); c=p.coeffs()
        for m in range(MM):
            for n in range(NN): j=(m+2*(M-1))*W+n+2*(N-1); a[m,n]=int(c[j]) if j<len(c) else 0
        o.append(a)
    return o
def residual(w,mu,e):
    """returns 4*2^(2e) * S Omega^+ as integers, on the full support (2M-1, 2N-1)"""
    M,N=w[0][0].shape; MM,NN=2*M-1,2*N-1; pr=lambda X:tuple(x*(1-2*(np.arange(N)%2)) for x in X); L=lambda X:lift(X,M,N)
    a,b,c,d=map(L,w); B,C,D=[L(tuple(-x for x in pr(X))) for X in w[1:]]
    ab=a*(b+B); aa=a*a; bB=b*B; s=b*b+B*B; q=[None]*4
    q[0]=aa-a*(b*2+B*6-C*4)+s-bB*2+(C*(B-b)-D*D)*4
    q[1]=aa-ab*2+s-bB*6; q[2]=ab*2-aa-s+bB*2-(D*d)*4; q[3]=(D*b+d*B)*-4
    Q=[drop(z,M,N,MM,NN) for z in q]; n=np.array([int(k) for k in range(NN)],object); mm=np.array([int(k) for k in range(MM)],object)[:,None]
    
    def ex(X):
        o=[np.zeros((MM,NN),object) for _ in X]
        for u,x in zip(o,X): u[:M,:N]=x
        return o
    W=[ex(X) for X in w]
    def da(x,p): k=n*x; T=np.zeros_like(k); [T.__setitem__((slice(None),slice(r,None,p)),np.cumsum(k[:,r::p][:,::-1],1,dtype=object)[:,::-1]) for r in range(p)]; return x+2*T-k
    def dx(x):
        o=np.zeros_like(x)
        for k in range(NN-2,-1,-1): o[:,k]=2*x[:,k+1]-(o[:,k+2] if k+2<NN else 0)
        return o
    P=lambda x:x*(1-2*(n%2)); g=[None,lambda j:dx(W[0][j]+W[1][j]-P(W[1][j])),lambda j:dx(-W[0][j]),lambda j:dx(W[3][j]-P(W[3][j]))]; out=[]
    for i in range(4):
        r=[]
        for j in (0,1):
            t=4*mu*(da(W[i][j],2 if i==0 else 1)+(g[i](j) if i else 0))+2*mm*(-W[i][1] if j==0 else W[i][0])*2**e+Q[i][j]   # d_tau = i m/2
            r.append(t*(n%2) if i==0 else t)
        out.append(r)
    return out
def upnorm(X,den,k1,k2):
    """upper bound of the weighted l1 norm (|Re|+|Im|) of integers/den, exact rationals then rounded up"""
    k1,k2=Fr(k1),Fr(k2); t=[]
    for r in X:
        M,N=r[0].shape; T=np.array([[abs(int(x))+abs(int(y)) for x,y in zip(u,v)] for u,v in zip(*r)],object); q=k2.denominator; p=k2.numerator; wn=np.array([(1 if n==0 else 2)*p**n*q**(N-n) for n in range(N)],object); s=0
        for m in range(M): s+=Fr(int(T[m]@wn),q**N)*(1 if m==0 else 2)*k1**m
        t.append(s/den)
    return t
up=lambda f:float(np.nextafter(float(f),np.inf))
if __name__=='__main__':
    mu,C=load_refa(); w,mi=to_int(C,mu,80); r=residual(w,mi,80); v=sum(upnorm(r,4*2**160,Fr(65,64),Fr(5,4))); print('RefA: ||S Omega||',float(v),'in units 2^-32:',float(v*2**32),'RT print 2209'); assert 2200<v*2**32<=2209
    s=RT(81,201); F=s.F(mu,pad(C,81,201)); E=np.array([[[float(Fr(int(x),4*2**160)) for x in u] for u in p[0]] for p in r]); print('floating point against exact',abs(F.real-E).max())
