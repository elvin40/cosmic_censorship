"""Overdetermined jet test. Unknown: Taylor coefficients of (z,J) to order n in s at tau=0 (Y=d_s there), and sqrt(w) at s=0.
Equations: all Taylor coefficients of total degree <= n-1 in (tau,s) of F=8 Re tr Q^2 ('F'), or of tr Q^2 and tr Q^3 ('IJ'), Q=E+iB.
Levenberg-Marquardt from random starts, with n increased step by step."""
import sys, io, contextlib, numpy as np, sympy as sp
sys.path.insert(0,'../t2_twist_2')
with contextlib.redirect_stdout(io.StringIO()): import curvature as C
mode=sys.argv[1]; starts=int(sys.argv[2]); N=int(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4]))
class S:  # batch of truncated series c[batch, i(tau), j(s)], i+j<=n
    n=1
    def __init__(a,c): a.c=c
    def __add__(a,b): 
        if isinstance(b,S): return S(a.c+b.c)
        c=a.c.copy(); c[:,0,0]+=b; return S(c)
    __radd__=__add__
    def __neg__(a): return S(-a.c)
    def __sub__(a,b): return a+(-b)
    def __rsub__(a,b): return (-a)+b
    def __mul__(a,b):
        if not isinstance(b,S): return S(a.c*b)
        n=S.n; o=np.zeros_like(a.c)
        for i in range(n+1):
            for j in range(n+1-i): o[:,i:,j:]+=a.c[:,i,j][:,None,None]*b.c[:,:n+1-i,:n+1-j]
        return S(o*MASK[n])
    __rmul__=__mul__
    def __pow__(a,k):
        r=a
        for _ in range(k-1): r=r*a
        return r
MASK={n:(np.add.outer(np.arange(n+1),np.arange(n+1))<=n)*1. for n in range(1,N+1)}
def ds(a): c=np.zeros_like(a.c); c[:,:,:-1]=a.c[:,:,1:]*np.arange(1,S.n+1); return S(c)
def solve(p):  # p[batch,4(n+1)+1] -> series of zP,zQ,JP,JQ,sw,la (la=ln of Y/ds factor, squared)
    n=S.n; b=len(p); u=[S(np.zeros((b,n+1,n+1))) for _ in range(6)]
    for k in range(4): u[k].c[:,0,:]=p[:,k*(n+1):(k+1)*(n+1)]
    u[4].c[:,0,0]=p[:,-1]; m=np.zeros_like(u[5].c); u[5]=S(m); u[5].c[:,0,0]=1.   # u5 = factor a in Y=a d_s
    for j in range(n):  # constraint d_s sw = sw z.J/2
        r=u[4]*(u[0]*u[2]+u[1]*u[3])*.5; u[4].c[:,0,j+1]=r.c[:,0,j]/(j+1)
    for i in range(n):
        zP,zQ,JP,JQ,s,a=u; w=s*s; x=zP+(-1.); Y=lambda f:a*ds(f); e=zP*zP+zQ*zQ+JP*JP+JQ*JQ
        r=[-Y(JP)+w*zP*.5-zQ*zQ+JQ*JQ,-Y(JQ)+w*zQ*.5+x*zQ-JP*JQ,(w*.5+(-1.))*JP-Y(zP),(w*.5+(-1.))*JQ-Y(zQ)-x*JQ+JP*zQ,s*(1.-e*.25+w*.25),a*(w*.5+(-1.))]
        for k in range(6): u[k].c[:,i+1,:]=r[k].c[:,i,:]/(i+1)
    return u
E6=[C.E[0,0],C.E[0,1],C.E[0,2],C.E[1,1],C.E[1,2]]; B6=[C.B[0,0],C.B[0,1],C.B[0,2],C.B[1,1],C.B[1,2]]
fq=sp.lambdify((C.zP,C.zQ,C.JP,C.JQ,C.sw)+C.dz,E6+B6,'math')
def eqs(p):
    u=solve(p); Y=lambda f:u[5]*ds(f); q=fq(*u[:5],*[Y(f) for f in u[:4]]); E,B=q[:5],q[5:]
    tr=lambda a,b:2.*(a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3]+a[4]*b[4])+a[0]*b[3]+a[3]*b[0]
    re=tr(E,E)-tr(B,B); im=tr(E,B)*2.
    out=[re]
    if mode=='IJ':
        mul=lambda X,Z:(X[0]*Z[0]-X[1]*Z[1],X[0]*Z[1]+X[1]*Z[0]); q=[(E[i],B[i]) for i in range(5)]; neg=lambda X:(-X[0],-X[1]); add=lambda X,Z:(X[0]+Z[0],X[1]+Z[1])
        a,b,c,d,f=q; g=neg(add(a,d)); det=add(add(mul(a,add(mul(d,g),neg(mul(f,f)))),neg(mul(b,add(mul(b,g),neg(mul(f,c)))))),mul(c,add(mul(b,f),neg(mul(d,c))))); out+=[im,det[0],det[1]]
    n=S.n; idx=[(i,j) for i in range(n) for j in range(n-i)]
    R=np.concatenate([np.stack([o.c[:,i,j] for i,j in idx],1) for o in out],1); return R,(re.c[:,0,0],im.c[:,0,0])
def lm(p,it=150):
    lam=1e-3; r=eqs(p[None])[0][0]; d=len(p)
    for k in range(it):
        h=1e-6*(1+abs(p)); P=np.concatenate([p+np.diag(h),p-np.diag(h)]); Rr=eqs(P)[0]; J=((Rr[:d]-Rr[d:])/(2*h[:,None])).T
        H=J.T@J; ok=False
        for _ in range(12):
            dp=np.linalg.lstsq(np.r_[J,np.sqrt(lam)*np.diag(np.sqrt(np.diag(H)+1e-10))],np.r_[-r,np.zeros(d)],rcond=None)[0]; rn=eqs((p+dp)[None])[0][0]
            if np.linalg.norm(rn)<np.linalg.norm(r): p=p+dp; ok=True; conv=np.linalg.norm(r)-np.linalg.norm(rn)<1e-4*np.linalg.norm(r); r=rn; lam=max(lam/10,1e-15); break
            lam*=5
        if not ok or np.linalg.norm(r)<1e-11 or (conv and k>40): break
    return p,np.linalg.norm(r)
n0=4 if mode=='F' else 2
for t in range(starts):
    S.n=n0; fac=np.array([1/2.**j for j in range(n0+1)]); p=np.r_[(rng.normal(size=(4,n0+1))*fac).ravel(),abs(rng.normal())+.2]; log=[]
    while True:
        with np.errstate(all='ignore'):
            try: p,r=lm(p)
            except Exception as ex: log.append('fail'); break
            R,(re,im)=eqs(p[None])
        ne=R.shape[1]; log.append(f'n={S.n}:{ne}/{len(p)} {r:.0e}')
        if r>1e-7 or S.n==N: break
        q=p[:-1].reshape(4,-1); S.n+=1; p=np.r_[np.c_[q,np.zeros(4)].ravel(),p[-1]]
    st=p[:-1].reshape(4,-1)[:,0]; print(f'start {t}: state {np.round(st,3)} sw {p[-1]:.3f} Im tr Q^2={im[0]:+.2e} |',' '.join(log[-4:]),flush=True)
