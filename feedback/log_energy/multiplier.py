"""Check the exact multiplier identity behind the trilinear estimate.
F = E+iH solves w F = i xi x F, so F = c m(n)m(n), n = xi/w (signed), n x m = -i m.
Triple xi1+xi2=xi3; D = w1+w2-w3. |k:F2 F3*| = |m1.m2||m1.m3*||m2.m3*| (unit k)."""
import numpy as np
rng=np.random.default_rng(0)
def m(n):
    a=np.cross(n,rng.normal(size=3)); a/=np.linalg.norm(a); b=np.cross(n,a)
    v=(a+1j*b)/np.sqrt(2); assert np.allclose(np.cross(n,v),-1j*v); return v
worst=0; ratio=0
for _ in range(200000):
    x1=rng.normal(size=3)*10**rng.uniform(-3,3); x2=rng.normal(size=3)
    if rng.random()<.4: x2=x1*rng.normal()+1e-3*rng.normal(size=3)*np.linalg.norm(x1)
    x3=x1+x2; s=rng.choice([-1,1],3); w=s*np.array([np.linalg.norm(v) for v in (x1,x2,x3)])
    n=[x1/w[0],x2/w[1],x3/w[2]]; D=w[0]+w[1]-w[2]
    if abs(D)<1e-7*abs(w).max(): continue
    M=[m(v) for v in n]; hel=rng.random()<.5; e=M[0] if hel else M[0].conj()
    num=abs(w[0])*abs(np.einsum('ab,ac,bc->',np.outer(e,e),np.outer(M[1],M[1]),np.outer(M[2],M[2]).conj()))
    c2=lambda i,j:(1+n[i]@n[j])/2
    # exact claim
    if hel: q=abs(w[0]+w[1]+w[2])/(4*abs(w[1]))*c2(0,2)*c2(1,2)
    else:   q=abs(w[0]-w[2]-w[1])/(4*abs(w[2]))*c2(0,1)*c2(1,2)
    err=abs(num/abs(D)-q)/(1+q); worst=max(worst,err*(abs(D)/abs(w).max()))
    assert err*abs(D)/abs(w).max()<1e-9
    a=abs(w); ratio=max(ratio,num/abs(D)*4*min(a[1],a[2])/a.sum())
print("identity error (weighted)",worst,"; sup |mult|*4min(|xi2|,|xi3|)/(sum) =",ratio)
