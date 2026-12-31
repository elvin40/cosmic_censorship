"""minimum of W4/K2^2 over data phi_v=polynomial of degree 5, any D. Basis whitened with respect to K2, quartic form interpolated from exact values, minimizer re-evaluated in rational arithmetic"""
import numpy as np,itertools as it
from fractions import Fraction as F
from w4d import W,solve,mul,ix,Iy,sh,add
from scipy.optimize import minimize
from multiprocessing import Pool
import sys;n=int(sys.argv[1]);I4=list(it.combinations_with_replacement(range(n),4))
f4=lambda c:np.array([np.prod(c[list(i)]) for i in I4])
R=lambda z:[F(float(x)) .limit_denominator(10**12) for x in z]
def K2(c,N,y):
    p=solve({}, {(0,m):x for m,x in enumerate(c)},N/2);k=Iy(add((N-1,sh(ix(mul(p,p),N),1))));return sum(a*y**i*(1-y)**j for (i,j),a in k.items())
def job(t):
    D,y=F(t[0]),F(t[1]);N=D-2;e=np.eye(n,dtype=int);u=lambda *q:[F(int(sum(e[a][m] for a in q))) for m in range(n)]
    d=[K2(u(a),N,y) for a in range(n)];G=[[d[a] if a==b else (K2(u(a,b),N,y)-d[a]-d[b])/2 for b in range(n)] for a in range(n)]
    # exact Gram-Schmidt (rational), then scaling
    B=[]
    ip=lambda x,z:sum(x[a]*G[a][b]*z[b] for a in range(n) for b in range(n))
    for a in range(n):
        x=u(a)
        for b in B: x=[p-ip(x,b)/ip(b,b)*q for p,q in zip(x,b)]
        q=F(1/float(ip(x,x))**.5).limit_denominator(10**6);B.append([q*z for z in x])
    B=[[F(round(z*10**11),10**11) for z in b] for b in B]
    ev=lambda c:W([F(round(sum(float(ci)*float(b[m]) for ci,b in zip(c,B))*10**10),10**10) for m in range(n)],N,y)
    rng=np.random.default_rng(1);C=rng.normal(size=(len(I4)+40,n));C/=np.linalg.norm(C,axis=1)[:,None];V=np.array([[float(z) for z in ev(c)] for c in C])
    A=np.array([f4(c) for c in C]);q4=np.linalg.lstsq(A,V[:,1],rcond=None)[0];fun=lambda c:(f4(c)@q4)/(c@c)**2
    b=min((minimize(fun,rng.normal(size=n),method='BFGS') for _ in range(60)),key=lambda r:r.fun);x=b.x/np.linalg.norm(b.x);k,w=ev(x)
    return 'D %s y %s min W4/K2^2 = %.5f, exact at the minimizer %.5f, whitening error %.1e, phi_v coefficients %s'%(*t,b.fun,float(w/k**2),abs(V[:,0]-1).max(),[round(float(sum(ci*q[m] for ci,q in zip(R(x),B))),3) for m in range(n)])
if __name__=='__main__':
    with Pool(3) as P:
        for r in P.imap(job,[(D,y) for y in sys.argv[2].split(",") for D in sys.argv[3].split(",")]): print(r,flush=True)
