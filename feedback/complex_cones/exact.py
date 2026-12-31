"""Exact transition k^2=1/3, z=tanh(y), y=2q/sqrt3: theta=-(sqrt3 z+1)/(sqrt3+z), a=(1+z^2)/(3-z^2); on C dt=(1-z/sqrt3)dq, t=q-log(cosh y)/2.
1. The path of FAMILY_STRUCTURE 6.5 (family_structure/complexpath.py): refinement between grid points, continuous argument.
2. Smallest possible max|arg| over paths in the open strip 0<Im y<pi/2 by a grid search that tests each step at 60 points (diagonal of p and of N, with and without the factor t').
3. Width of the strip of analyticity in t on C. 4. Identities (sympy)."""
import os,sys; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../family_structure']
import numpy as np, io, contextlib, heapq, sympy as sp
with contextlib.redirect_stdout(io.StringIO()): import complexpath as cp
r3=3**.5; th,a=cp.th,cp.a; dt=lambda z:r3/2*(1-z/r3)/(1-z*z)
k2=lambda z:a(z)-2*z/(3-z*z)/dt(z)                                      # kappa^2=a-(log(1+a))_t on C
dp=lambda z:(1+a(z))*th(z)**2-a(z); dN=lambda z:(1+a(z))*(2*th(z)**2+k2(z))-2*a(z)-1
Z=sp.symbols('z'); A=(1+Z**2)/(3-Z**2); Th=-(sp.sqrt(3)*Z+1)/(sp.sqrt(3)+Z); K2=sp.simplify(A-sp.diff(sp.log(1+A),Z)*2/sp.sqrt(3)*(1-Z**2)/(1-Z/sp.sqrt(3)))
print('kappa^2 on C =',sp.factor(K2)); P=sp.factor(sp.together((1+A)*Th**2-A)); Q=sp.factor(sp.together((1+A)*(2*Th**2+K2)-2*A-1)); print('d_p =',P,'\nd_N =',Q)
for nm,e in (('d_p',P),('d_N',Q)): n,d=sp.fraction(e); print(nm,'zeros',[complex(v) for v in sp.Poly(n,Z).nroots(8)],'poles',[(float(k),m) for k,m in sp.roots(sp.Poly(d,Z)).items()])
for N in (300,1000):
    b,p=cp.bott(N,3.,9); S=np.concatenate([u+(v-u)*np.linspace(0,1,2001)[:-1] for u,v in zip(p[:-1],p[1:])]); w=np.unwrap(np.angle(dp(S))); j=abs(np.angle(dp(S))).argmax()
    print('1. grid %d: value at the grid points %.3f pi; along the refined path max|arg d| %.4f pi at z=%.4f%+.4fi, total change of the argument %.3f pi'%(N,b/np.pi,abs(np.angle(dp(S))).max()/np.pi,S[j].real,S[j].imag,(w[-1]-w[0])/np.pi))
def best(f,ny=60,nx=161,Y=3.,top=.999):
    """grid in y: |Re y|<=Y, 0<=Im y<=top*pi/2; a step costs the largest |arg f(z(y))| on 60 points; f includes nothing about the direction"""
    X=np.linspace(-Y,Y,nx); T=np.linspace(0,top*np.pi/2,ny); s=(0,0); t=(0,nx-1); B={s:0.}; h=[(0.,s)]; u=np.linspace(0,1,60)
    while h:
        b,p=heapq.heappop(h)
        if p==t: return b
        if b>B[p]: continue
        for i in(-1,0,1):
            for j in(-1,0,1):
                q=(p[0]+i,p[1]+j)
                if (i or j) and 0<=q[0]<ny and 0<=q[1]<nx:
                    y0=X[p[1]]+1j*T[p[0]]; y1=X[q[1]]+1j*T[q[0]]; g=np.angle(f(np.tanh(y0+(y1-y0)*u))); c=max(b,abs(g).max(),np.pi*(abs(np.diff(g)).max()>np.pi))   # a jump of the principal value is a crossing of the negative axis
                    if c<B.get(q,9): B[q]=c; heapq.heappush(h,(c,q))
for nm,f in (('d_p',dp),('d_N',dN)): print('2. %s: smallest possible max|arg| in the strip, steps refined: %.4f pi'%(nm,best(f)/np.pi),flush=True)
print('2. constant height Im y=eta: total change of arg/pi for d_p, d_N:',[(e,round(float((lambda w:(w[-1]-w[0])/np.pi)(np.unwrap(np.angle(dp(np.tanh(np.linspace(-9,9,200001)+1j*e)))))),3),round(float((lambda w:(w[-1]-w[0])/np.pi)(np.unwrap(np.angle(dN(np.tanh(np.linspace(-9,9,200001)+1j*e)))))),3)) for e in (.01,.5,1.,1.5)])
y=np.arctanh(r3+0j); y=abs(y.real)+1j*np.pi/2; q=r3/2*y; t=q-np.log(np.cosh(y))/2; print('3. dt/dq=0 at z=sqrt3 (2m/r=1): Im t = %.6f, (sqrt3-1)pi/4 = %.6f; curvature singularity r=0 at Im q = sqrt3 pi/4 = %.4f'%(t.imag,(r3-1)*np.pi/4,r3*np.pi/4))
