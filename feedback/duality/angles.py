"""Order 6 count at Kasner (-1,2,2)/3, and membership of the closed-form angles in the admissible jets; balance law numbers."""
from rotation import *
import sympy as sp
p,den,m=(-1,2,2),3,5
print('order 6:',run(p,den,6),flush=True)
th,N=run(p,den,m,ret=True); ix={q:i for i,q in enumerate(th)}
def jet(terms): # terms: (coef, num/3 power of t, (a,b,c) powers)
    v=[0]*len(th)
    for cf,pw_,(a,b,c) in terms:
        s=powser(pw_,3,m)
        for k in range(m+1):
            if (k,a,b,c) in ix: v[ix[k,a,b,c]]=(v[ix[k,a,b,c]]+cf*s[k])%P
    return v
def rank(M):
    M=[[int(a) for a in r] for r in M]; r=0
    for j in range(len(M[0])):
        k=next((i for i in range(r,len(M)) if M[i][j]),None)
        if k is None: continue
        M[r],M[k]=M[k],M[r]; iv=inv(M[r][j]); M[r]=[a*iv%P for a in M[r]]
        for i in range(r+1,len(M)):
            if M[i][j]: f=M[i][j]; M[i]=[(a-f*b)%P for a,b in zip(M[i],M[r])]
        r+=1
        if r==len(M): break
    return r
b=rank(N); print('dimension',b); third=inv(3); o=(0,0,0)
T={'t^(-2/3)':[(1,-2,o)],'y t^(-2/3)':[(1,-2,(0,1,0))],'z t^(-2/3)':[(1,-2,(0,0,1))],'1-(y^2+z^2)/(3 t^(2/3))':[(1,0,o),(P-third,-2,(0,2,0)),(P-third,-2,(0,0,2))],
 'control: 1':[(1,0,o)],'control: x t^(-2/3)':[(1,-2,(1,0,0))],'control: t^(-1/3)':[(1,-1,o)],'control: 1-(y^2+z^2)/(2 t^(2/3))':[(1,0,o),(P-inv(2),-2,(0,2,0)),(P-inv(2),-2,(0,0,2))]}
for k,v in T.items(): print(k,'admissible:',rank(list(N)+[jet(v)])==b)
# balance on Kasner: X^0 sqrt(g) = p1p2p3 t^-2, V(t)=V1 t^2 (sum c_i=2), I = -2 p1p2p3 t^-4
t,q,V=sp.symbols('t P V'); X0=q/t**2*V*t**2; bulk=-2*q*t**-4*t*V*t**2
print('slice term d/dt:',sp.diff(X0,t),' bulk per d log t:',sp.simplify(bulk*t),' flux through N = bulk (slice terms cancel)')
