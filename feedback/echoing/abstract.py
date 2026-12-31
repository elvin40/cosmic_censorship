"""Self-check of the abstract statements: window proposition on random maps, and the 2x2 example with a1>0 and decay."""
import numpy as np
r=np.random.default_rng(0); n=6; used=0
for _ in range(20000):
    A=r.normal(size=(n,n))*r.uniform(.05,1); A[0,0]=r.uniform(1,12); g,t,s,p=A[0,0],np.linalg.norm(A[1:,0]),np.linalg.norm(A[0,1:]),np.linalg.norm(A[1:,1:],2)
    if g>p and (g-p)**2>4*t*s:
        k=((g-p)-np.sqrt((g-p)**2-4*t*s))/(2*s); used+=1; assert max(abs(np.linalg.eigvals(A)))>=g-s*k-1e-9 and t+p*k<=k*(g-s*k)+1e-9
L=np.array([[1.,-3.],[3.,-2.]]); w=np.linalg.eigvals(L); assert L[0,0]>0 and w.real.max()<0; print('ok',used,w)
