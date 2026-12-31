"""Fourth-order coefficient W4(y,1) for polynomial data in D=N+2 dimensions, exact polynomial algebra (Fractions or floats). physical family e=N/2, n=f=N-1.
polynomials in (y,x), x=v-y, dict {(i,j):c}"""
from fractions import Fraction as F
def add(*T):
    o={}
    for c,A in T:
        for k,a in A.items(): o[k]=o.get(k,0)+c*a
    return o
def mul(A,B):
    o={}
    for (i,j),a in A.items():
        for (k,l),b in B.items(): o[i+k,j+l]=o.get((i+k,j+l),0)+a*b
    return o
def sh(A,m): return {(i,j+m):a for (i,j),a in A.items() if a!=0}          # times x^m
def ix(A,s): return {(i,j):a/(s+j+1) for (i,j),a in A.items()}               # x^-(s+1) int_0^x x^s A
def ctr(A): return {(i,0):a for (i,j),a in A.items() if j==0}
def Dy(A):                                                                   # d/dy at fixed v
    o={}
    for (i,j),a in A.items():
        if i: o[i-1,j]=o.get((i-1,j),0)+i*a
        if j: o[i,j-1]=o.get((i,j-1),0)-j*a
    return o
from math import comb
def Iy(A):
    """int_0^y du A(u,v-u), as polynomial in (y,x)"""
    o={}
    for (i,j),a in A.items():                                                # u^i (v-u)^j -> powers of v,u
        for m in range(j+1):
            c=a*comb(j,m)*(-1)**m/F(i+m+1) if isinstance(a,F) else a*comb(j,m)*(-1)**m/(i+m+1)
            for l in range(j-m+1): o[i+m+1+l,j-m-l]=o.get((i+m+1+l,j-m-l),0)+c*comb(j-m,l)
    return o
def solve(src,top,e):
    """q_y=(e/x)(q-e x^-e int x^(e-1) q)+src, q(0,x)=top[(0,m)]"""
    q={};degs={i+j+1 for (i,j) in src}|{j for (_,j) in top}
    for m in degs:
        a=top.get((0,m),0);q[0,m]=a
        for j in range(m,0,-1):
            a=(src.get((m-j,j-1),0)+(j+e*j/(e+j))*a)/(m-j+1);q[m-j+1,j-1]=a
    return q
def W(coef,N,y,out=False):
    """data phi_v=sum coef[m] v^m; returns K2,W4 at (y,1)"""
    one=type(coef[0])(1);e=N*one/2;f=n=N-1
    p=solve({}, {(0,m):c for m,c in enumerate(coef)},e);p2=mul(p,p)
    G=sh(ix(p2,1),2);I=ix(p2,N)                                             # int x^N p^2=x^(N+1) I ; K_y=f x I
    k=Iy(add((f,sh(I,1))));kc=ctr(k);S=sh(ix(k,0),1);S1=ix(k,0)              # S1=S/x
    nu=add((-1,kc),(1,sh(ix(add((f,sh(I,1))),0),1)))
    fy=add((e,ix(p,e-1)))
    B=add((e,mul(nu,p)),(e,mul(k,fy)),(e,mul(S1,add((1,p),(-1,fy)))),(-e*e*e,mul(S1,ix(p,e-1))),
          (-e*e,ix(add((1,mul(nu,p)),(-(e-1),mul(S1,p))),e-1)))
    assert all(abs(a)<1e-9 for (i,j),a in B.items() if j==0)
    q3=solve(sh({k_:a for k_,a in B.items() if k_[1]>0},-1),{},e)
    inn=add((1,mul(G,p2)),(2,mul(p,q3)),(1,mul(k,p2)),(-N,mul(S1,p2)))       # p3=q3+k p
    k4=Iy(sh(add((-f,mul(kc,I)),(f*(n+1),mul(S1,I)),(f,ix(inn,N))),1))
    ev=lambda A:sum(a*y**i*(1-y)**j for (i,j),a in A.items())
    K2=ev(k);return K2,ev(k4)-K2*K2/2
if __name__=='__main__':
    print('D=4 h=v',W([F(1,2)],F(2),F(1)),'expected 1/24 37/17280');print('D=4 h=v^2',W([F(0),F(2,3)],F(2),F(1)),'expected 7/90 4073/729000')
    for m in range(3):
        print('data v^%d, W4/K2^2 at arrival:'%(m+1),[(D,round(float((lambda t:t[1]/t[0]**2)(W([F(0)]*m+[F(1)],F(D)-2,F(1)))),4)) for D in ('3.01','3.5',4,5,6,8,11,20,50,200,1000)])
    a=W([F(1)],F(2),F(1))
    import numpy as np
    from scipy.optimize import minimize
    rng=np.random.default_rng(0)
    for D in(3.1,3.5,4,5,6,8,11,20,50):
        for y in(1.,.7):
            b=(9e9,)
            for t in range(6):
                fun=lambda c:(lambda t:t[1]/t[0]**2)(W([float(z) for z in c/np.linalg.norm(c)],D-2.,y))
                r=minimize(fun,rng.normal(size=5),method='Nelder-Mead',options=dict(maxiter=1200,xatol=1e-5,fatol=1e-8));b=min(b,(r.fun,tuple(np.round(r.x/np.linalg.norm(r.x),3))))
            print('min over 5 coefficients D',D,'y',y,b,flush=True)
