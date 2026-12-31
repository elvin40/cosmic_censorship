import numpy as np, sympy as sp
out=[]
def P(*a):
    print(*a)
# 1. geometry: cell limit coordinates, conformal box, Killing fields
u,V,y1,y2,w=sp.symbols('u V y1 y2 w')
X1,X2,U=V*y1,V*y2,u+V*(y1**2+y2**2)/4
J=sp.Matrix([U,V,X1,X2]).jacobian([u,V,y1,y2])
m=sp.Matrix([[0,-2,0,0],[-2,0,0,0],[0,0,1,0],[0,0,0,1]])
P('1 metric in (u,V,y):',sp.simplify(J.T*m*J).tolist())
Uu,XX,YY=sp.symbols('U X Y'); f=sp.Function('f')
co=[Uu,V,XX,YY]
def lie(xi,g):
    return sp.simplify(sp.Matrix(4,4,lambda a,b: sum(g[c,b]*sp.diff(xi[c],co[a])+g[a,c]*sp.diff(xi[c],co[b]) for c in range(4))))
P('1 L_K m for K=V^2 d_V+V X d_X+X^2/4 d_U :',lie([(XX**2+YY**2)/4,V**2,V*XX,V*YY],m).tolist())
P('1 L_Y m for Y=V d_X+X/2 d_U:',lie([XX/2,0,V,0],m).tolist())
# 2. linearized wave gauge: solve for d_U h_VV, d_U h_VX
co=[Uu,V,XX,YY]; mi=m.inv(); h={}
for a in range(4):
    for b in range(a,4): h[a,b]=h[b,a]=sp.Function('h'+'UVXY'[a]+'UVXY'[b])(*co)
tr=sum(mi[a,b]*h[a,b] for a in range(4) for b in range(4))
G=[sum(mi[e,f_]*sp.diff(h[f_,b],co[e]) for e in range(4) for f_ in range(4))-sp.diff(tr,co[b])/2 for b in range(4)]
P('2 dU hVV =',sp.solve(G[1],sp.diff(h[1,1],Uu))[0]); P('2 dU hVX =',sp.solve(G[2],sp.diff(h[1,2],Uu))[0])
# 3. linear gain: -d_u d_w Phi + Lap_y Phi=0 , Phi=0 at u=0, w from -1 to 0. h=Phi/V. scale-invariant cell norm at V=M
rng=np.random.default_rng(1)
n=96;L=8.0;nu=129;du=1/(nu-1)
k=2*np.pi*np.fft.fftfreq(n,L/n);K2=(k[:,None]**2+k[None]**2)
y=(np.arange(n)-n/2)*L/n;Y=np.stack(np.meshgrid(y,y,indexing='ij'))
uu=np.linspace(0,1,nu)
def cum(F): 
    G=np.zeros_like(F);G[1:]=np.cumsum((F[1:]+F[:-1])/2*du,0);return G
def norm(Ph,M,jm):  # sum_{1<=i+j<=jm} || d_u^j (M^{-1/2} d_y)^i h ||, L2(du dy'), h=Phi/M, y'=sqrt(M) y, |y'|<=2
    F=np.fft.ifft2(Ph,axes=(1,2)).real; R2=(Y**2).sum(0); mask=(R2<=4/M+1e-9)
    tot=0
    for i in range(jm+1):
        Fi=np.fft.ifft2(Ph*(K2[None]**(i/2)),axes=(1,2)).real
        for j in range(jm+1-i):
            if i+j==0: continue
            D=Fi
            for _ in range(j): D=np.gradient(D,du,axis=0,edge_order=2)
            tot+= M*M**(-i)*M**-2*(D[:,mask]**2).sum()*du*(L/n)**2/1
    return tot**.5
P('3 ratio N(M)/N(1) * sqrt(M); columns M=1,4,16,64 (bounded = gain M^-1/2)')
for t in range(6):
    A=sum(rng.normal()*np.exp(-((Y[0]-rng.normal()*.5)**2+(Y[1]-rng.normal()*.5)**2)*rng.uniform(1,4))[None]*(np.sin(rng.uniform(2,14)*uu)*uu**4)[:,None,None] for _ in range(5))
    Ph=np.fft.fft2(A,axes=(1,2)).astype(complex); W=-1.; N0=norm(Ph,1,3);res=[1.]
    for M in(4,16,64):
        st=80; dw=(-1/M-W)/st
        for _ in range(st):
            f1=lambda p:-K2[None]*cum(p)
            a=f1(Ph);b=f1(Ph+dw/2*a);c=f1(Ph+dw/2*b);d=f1(Ph+dw*c);Ph=Ph+dw/6*(a+2*b+2*c+d)
        W=-1/M;res.append(norm(Ph,M,3)/N0*M**.5)
    P('  ',np.round(res,3))
# 4. blueshift budget: int D^2 domega =4pi for boosted observers in flat space, and Hoelder step
from scipy.integrate import quad
for b in(0,.5,.9,.99):
    g=(1-b*b)**-.5
    I=2*np.pi*quad(lambda c:(g*(1-b*c))**-2,-1,1)[0]; m1=.5*quad(lambda c:g*(1-b*c),-1,1)[0]
    P('4 beta',b,'int D^2/4pi =',round(I/4/np.pi,6),' mean du/dtau =',round(m1,4),'>=1')
# 5. window ODE: du/dtau=1/D at the largest D allowed by |A|=pi*delta/H : tau finite?
for p in(1,2,3): 
    P('5 |A|~delta^%d: tau integral of |A|^{-1/2} d delta converges:'%p, p/2<1)
