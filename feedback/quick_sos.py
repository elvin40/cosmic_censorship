# Is W4 - kappa*W2^2 a sum of squares on small finite bases? (SOS => nonnegative on that subspace; largest kappa by SDP)
import sys,itertools,numpy as np,cvxpy as cp
from quick_w4 import W24
n=int(sys.argv[1]) if len(sys.argv)>1 else 401;x=np.linspace(0,1,n);rng=np.random.default_rng(1)
def mons(m,d): return [e for e in itertools.product(range(d+1),repeat=m) if sum(e)==d]
def fitpoly(vals,C,M): 
    A=np.array([[np.prod(c**np.array(e)) for e in M] for c in C]);co,res,rk,sv=np.linalg.lstsq(A,vals,rcond=None);return co,np.abs(A@co-vals).max()/np.abs(vals).max()
bases={'cos1-3,sin1-2':np.array([np.cos(np.pi*k*x) for k in (1,2,3)]+[np.sin(np.pi*k*x) for k in (1,2)]),
       'Legendre 1-5':np.array([np.polynomial.legendre.Legendre.basis(k,domain=[0,1])(x) for k in range(1,6)]),
       '5 bumps':np.array([np.exp(-((x-c)/.14)**2) for c in np.linspace(.1,.9,5)]),
       '5 steps':np.array([np.tanh(40*(x-c)) for c in np.linspace(.1,.9,5)])}
for name,B in bases.items():
    m=len(B);M4=mons(m,4);M2=mons(m,2)
    C=rng.standard_normal((3*len(M4),m));V=np.array([W24(c@B) for c in C])
    p4,e4=fitpoly(V[:,1],C,M4);p2,e2=fitpoly(V[:,0],C,M2)
    # W2^2 coefficients in M4
    idx={e:i for i,e in enumerate(M4)};sq=np.zeros(len(M4))
    for i,a in enumerate(M2):
        for j,b in enumerate(M2): sq[idx[tuple(np.add(a,b))]]+=p2[i]*p2[j]
    N=len(M2);G=cp.Variable((N,N),PSD=True);k=cp.Variable()
    cons=[]
    for e,i in idx.items():
        terms=[G[a,b] for a in range(N) for b in range(N) if tuple(np.add(M2[a],M2[b]))==e]
        cons.append(sum(terms)==p4[i]-k*sq[i])
    pr=cp.Problem(cp.Maximize(k),cons);pr.solve(solver=cp.CLARABEL)
    # also the minimum of W4/W2^2 on this subspace by sampling + local search, for comparison
    from scipy.optimize import minimize
    f=lambda c:(np.array([np.prod(c**np.array(e)) for e in M4])@p4)/((np.array([np.prod(c**np.array(e)) for e in M2])@p2)**2)
    lo=min(minimize(f,rng.standard_normal(m),method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-7,'fatol':1e-10}).fun for _ in range(30))
    print(name,'| fit errors %.1e %.1e'%(e4,e2),'| SOS status',pr.status,'largest kappa with SOS certificate: %.4f'%k.value,'| min of W4/W2^2 by search: %.4f'%lo,flush=True)
