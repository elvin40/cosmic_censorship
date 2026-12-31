"""S-procedure / SOS test for quantities L monotone along outgoing cones UNDER the untrapped hypothesis.
Exact moment system on a cone in E (affine s, g(L,K)=2): with A=area, G=-int theta_in, T=int theta_out, B=int a theta_out=2A-G,
 A'=T, G'=8pi-2Z, T'=m/2-S; free moments Z=int|zeta|^2>=0, S=int|chi_hat|^2>=0, m=int theta_out^2>=T^2/A.
Scale-invariant state: g=G/A in [0,2], T/(8pi)=t>=0, r=8 pi s/G. Units 8pi=1 below.  A d/ds g = 1-2z-g t ; A d/ds t = M/2-S', M>=t^2.
Find polynomial L (degree dL) with A dL/ds = SOS + sum multipliers*hypotheses. Normalised so that sample mean of dL/ds is <=1; maximise it."""
import cvxpy as cp, numpy as np, itertools, sys
def monos(n,d): return [e for e in itertools.product(range(d+1),repeat=n) if sum(e)<=d]
class P(dict):                      # polynomial: exponent -> cvxpy expr/number
    def __add__(s,o):
        r=P(s)
        for k,v in o.items(): r[k]=r[k]+v if k in r else v
        return r
    def __mul__(s,o):
        r=P()
        for a,u in s.items():
            for b,v in o.items():
                k=tuple(i+j for i,j in zip(a,b)); w=v*u if isinstance(v,(int,float)) else u*v; r[k]=r[k]+w if k in r else w
        return r
def sos(n,d,cons):
    b=monos(n,d); Q=cp.Variable((len(b),len(b)),PSD=True); r=P()
    for i,x in enumerate(b):
        for j,y in enumerate(b):
            k=tuple(p+q for p,q in zip(x,y)); r[k]=r[k]+Q[i,j] if k in r else Q[i,j]
    return r
def solve(nv,names,rhs,hyp,dL,dS,inv,pts):
    """L polynomial in the first inv variables; rhs[i] = polynomial for derivative of variable i"""
    e=lambda i:tuple(int(j==i) for j in range(nv)); cons=[]
    M=[k for k in monos(inv,dL) if sum(k)]; c=cp.Variable(len(M)); D=P()
    for u,k in enumerate(M):
        for i in range(inv):
            if k[i]:
                kk=list(k)+[0]*(nv-inv); kk[i]-=1; D=D+P({tuple(kk):c[u]*k[i]})*rhs[i]
    R=sos(nv,dS,cons)
    for h in hyp: R=R+sos(nv,dS-(max(sum(k) for k in h)+1)//2,cons)*h
    for k in set(D)|set(R): cons.append(D.get(k,0)==R.get(k,0))
    val=sum(v*np.mean([np.prod([x**a for x,a in zip(p,k)]) for p in pts]) for k,v in D.items())
    cons+=[cp.abs(c)<=1]; pr=cp.Problem(cp.Maximize(val),cons); pr.solve(solver=cp.CLARABEL)
    print(names,'deg L',dL,'deg SOS',2*dS,pr.status,'max mean derivative %.3e'%pr.value, 'max|c| %.2e'%np.abs(c.value).max(),flush=True)
    return M,c.value
rng=np.random.default_rng(1)
# variables g,t | z,S,M
v=lambda i,n=5:P({tuple(int(j==i) for j in range(n)):1.}); one=P({(0,)*5:1.}); neg=lambda p:P({k:-x for k,x in p.items()}); sc=lambda a,p:P({k:a*x for k,x in p.items()})
g,t,z,S,M=[v(i) for i in range(5)]
rhs=[one+sc(-2,z)+neg(g*t), sc(.5,M)+neg(S)]
vis=[g,sc(2,one)+neg(g),t,z,S,M+neg(t*t)]
prod=[g*t,g*z,t*z,t*S,g*S]
pts=[(a,b,c,d,b*b+e) for a,b,c,d,e in zip(2*rng.random(200),rng.random(200),rng.random(200),rng.random(200),rng.random(200))]
for dL,dS in ((1,1),(2,2),(4,3)): solve(5,'g,t | visible hypotheses',rhs,vis+prod,dL,dS,2,pts)
# control: same machinery, false theorem removed: freeze t (delete T'), add r=s/A-type variable with r'=1-r t and hypothesis g>=r (true on flat cones)
r=t; # reuse slot 1 as r ; slot 3 as T
T=S; rhs2=[one+sc(-2,z)+neg(g*T), one+neg(r*T)]
hyp2=[g,sc(2,one)+neg(g),r,z,T]
pts2=[(a,a*b,c,d,0.) for a,b,c,d in zip(2*rng.random(200),rng.random(200),rng.random(200),rng.random(200))]
prod2=[g*T,g*z,r*T,r*z,z*T]
for dL,dS in ((1,1),(2,2),(4,3)): solve(5,'g,r=8pi s/A | visible',rhs2,hyp2+prod2,dL,dS,2,pts2)
gr=g+neg(r)
for dL,dS in ((2,2),(4,3)): M_,c=solve(5,'g,r | visible AND G>=8 pi s (control)',rhs2,hyp2+prod2+[gr,gr*T,gr*z,gr*g],dL,dS,2,pts2); print({k:round(x,3) for k,x in zip(M_,c) if abs(x)>1e-3})
