"""Kasner (-1,2,2)/3: null vectors at the past cone. T=-K. Packet energy density has the sign of -(k.T).
Counts sign of k.K for future null k at points of N; checks conservation of k.K along geodesics and the return identity."""
import numpy as np
from scipy.integrate import quad, solve_ivp
p=np.array([-1,2,2])/3
def pt(al): # t=1 point of N, direction c=(cos,sin,0)
    c=np.array([np.cos(al),np.sin(al)]); I=[quad(lambda w:3*w*w*c[i]*w**(-6*p[i])/np.sqrt(c[0]**2*w**2+c[1]**2*w**-4) if w>0 else 0,0,1)[0] for i in (0,1)]
    return np.array([I[0],I[1],0.])
rng=np.random.default_rng(0)
for al in (0.05,.2,.5,.9,1.3,np.pi/2):
    x=pt(al); K=np.r_[-1.,-(1-p)*x]      # -K; singularity at t->0, so future = decreasing t; tetrad comps at t=1
    n=rng.normal(size=(200000,3)); n/=np.linalg.norm(n,axis=1)[:,None]
    e=K[0]*-1*-1+0*n[:,0]; kT=-(-1.)*(K[0])+n@K[1:]   # k=(-1,n): g(k,-K)= -(-1)(K0)+n.K
    N2=-1+K[1:]@K[1:]
    print(f'alpha={al:.3f} |K|^2/t^2={N2:.4f} fraction of directions with negative energy {np.mean(kT>0):.4f}')
# return identity: 0=int D Dt(|s~|^2-|s|^2) for perturbation with equal end data (shoot on amplitude)
from scipy.optimize import brentq
def D(sig2): return solve_ivp(lambda l,y:[y[1],-.5*sig2(l)*y[0]],[0,1],[1,.2],rtol=1e-11,atol=1e-13,dense_output=True)
s0=lambda l:.3; A=.4
bump=lambda l:np.exp(-1/(l*(1-l))) *50 if 0<l<1 else 0.
# amplitude A of a sign-changing pulse sigma=s0+A*sin-type + shift c so that D'(1) returns
def sg(A,c): return lambda l:(s0(l)+bump(l)*(A*np.sin(4*np.pi*l)+c))**2
b=D(lambda l:s0(l)**2)
g=lambda c:D(sg(A,c)).y[:,-1]@np.array([-b.y[1,-1],b.y[0,-1]])
c=brentq(g,-.5,.2); s=D(sg(A,c))
I=quad(lambda l:b.sol(l)[0]*s.sol(l)[0]*(sg(A,c)(l)-s0(l)**2),0,1,epsabs=1e-12)[0]
print('return: c=',c,' int D D~ (|s~|^2-|s|^2)=',I)
