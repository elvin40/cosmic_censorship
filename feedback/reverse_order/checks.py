"""(1) Backward size of a unit perturbation at depth l in C^k. (2) Sharp order for uniqueness of eternal exterior orbits. (3) table for known rates."""
import numpy as np, sympy as sp
# (1) flat wave u=(f(t+r)-f(t-r))/r, f=l*phi(x/l): size ~1 at r~l,t=0; on t=-1 the pulse is at r~1
x=sp.symbols('x'); L=np.array([.02,.01,.005])
phi=sp.exp(-x**2)*(1+x)
for k in range(4):
    v=[]
    for l in L:
        X=np.linspace(-6,6,4001); r=1+l*X      # t+r=l X ; f(t-r) is zero there
        f=[l*sp.lambdify(x,sp.diff(phi,x,j))(X)*l**(-j) for j in range(k+1)]
        d=sum(sp.binomial(k,j)*f[j]*float((-1)**(k-j)*sp.factorial(k-j))*r**(-1.-(k-j)) for j in range(k+1)).astype(float)
        v.append(np.abs(d).max())
    s=np.polyfit(np.log(L),np.log(v),1)[0]; print('flat: C^%d size ~ l^%.3f (expected %d)'%(k,s,1-k)); assert abs(s-(1-k))<.05
# (2) model: d_tau + W w d_w = A d. Eternal solutions d=w^p exp((A-pW)tau); time-bounded ones have p=A/W exactly
w,A,W,p,t=sp.symbols('w A W p t',positive=True); d=w**p*sp.exp((A-p*W)*t)
assert sp.simplify(sp.diff(d,t)+W*w*sp.diff(d,w)-A*d)==0
print('eternal bounded solution: w^(A/W); so uniqueness needs order M > A/W and this is sharp in the model')
# (3) round model: metric order threshold 1/(1-kappa); H^(2+sigma) has Hoelder order sigma+1/2
for n,k in (('echoing 1',.386),('echoing 2',.661),('echoing 3',.768),('echoing 4',.825),('echoing 5',.859),('hedgehog, kappa=0',0.),('fixed nonrotating vacuum generator (upper bound)',0.)):
    print(f'{n}: metric C^k pulse small iff k < {1/(1-k):.3f}; exterior rigidity needs sigma > {1/(1-k)-.5:.3f}')
