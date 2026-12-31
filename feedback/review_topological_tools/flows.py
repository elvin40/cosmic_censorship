"""Finite-dimensional tests of Theorem A (maps = time-T maps of flows; the scalar F is searched by linear programming).
For a set S with unit leading direction v: c* = max over F in a finite trial space, |coefficients| <= 1, of min over samples of DF.v.
c* > 0 : hypothesis (F) holds.  c* -> 0 under refinement of the samples : no F in the trial space."""
import numpy as np; from scipy.optimize import linprog; from scipy.integrate import solve_ivp
rng=np.random.default_rng(0); p2=2*np.pi
def lp(G):                                  # rows: samples, columns: DF_i.v
    n=G.shape[1]; r=linprog(np.r_[np.zeros(n),-1],A_ub=np.c_[-G,np.ones(len(G))],b_ub=np.zeros(len(G)),bounds=[(-1,1)]*n+[(None,None)],method='highs'); assert r.status==0; return -r.fun
def solenoid(m,k,deg=3,nf=4):               # image of the core circle after k steps: a closed curve near S, tangent to the cone
    L=np.arange(m)/m; w=0*L+0j; dw=0*L+0j; dL=1.
    for _ in range(k): w,dw=w/4+np.exp(1j*p2*L)/2, dw/4+1j*np.pi*np.exp(1j*p2*L)*dL; L=2*L; dL*=2
    s=np.sqrt(dL**2+abs(dw)**2); vt=dL/s; vw=dw/s; x,y=w.real,w.imag; C=[]
    for j in range(nf+1):
        for tr,dt in ((np.cos(p2*j*L),-p2*j*np.sin(p2*j*L)),(np.sin(p2*j*L),p2*j*np.cos(p2*j*L))):
            for a in range(deg+1):
                for b in range(deg+1-a):
                    if j+a+b==0: continue
                    P=x**a*y**b; C.append(dt*P*vt+tr*((a*x**(a-1)*y**b if a else 0)*vw.real+(b*x**a*y**(b-1) if b else 0)*vw.imag))
    return np.array(C).T
print('solenoid (open basin):    c* = '+', '.join('%.1e (%d samples)'%(lp(solenoid(m,6)),m) for m in (500,1500,4500)))
# cat map: S = whole torus, basin = everything, v = irrational direction
def cat(m):
    X=rng.random((m,2)); v=np.array([(1+5**.5)/2,1]); v/=np.hypot(*v); C=[]
    for a in range(-3,4):
        for b in range(-3,4):
            if (a,b)>(0,0): ph=p2*(X@[a,b]); q=p2*(a*v[0]+b*v[1]); C+=[-q*np.sin(ph),q*np.cos(ph)]
    return np.array(C).T
print('cat map (S = whole space): c* = '+', '.join('%.1e (%d samples)'%(lp(cat(m)),m) for m in (500,2000,8000)))
# affine horseshoe with x-expansion 3 (order preserving on both strips), composed with a shear so that v is not constant: F = first coordinate
def cantor(n,m): return (2*rng.integers(0,2,(m,n))/3.**np.arange(1,n+1)).sum(1)
x,y=cantor(30,3000),cantor(30,3000); C=[]
for a in range(4):
    for b in range(4-a):
        if a+b: C.append((a*x**(a-1) if a else 0*x)*y**b)
c=lp(np.array(C).T); print('horseshoe (S chaotic):     c* = %.2f'%c); assert c>.5
X=rng.random(10**6); fr=[]
for n in range(12): X=np.where(X<=1/3,3*X,np.where(X>=2/3,3*X-2,np.nan)); fr.append(np.isfinite(X).mean())
print('   fraction of starts that stay near S for n steps: '+' '.join('%.3f'%f for f in fr[::3])+'  ((2/3)^n: '+' '.join('%.3f'%((2/3)**(n+1)) for n in range(0,12,3))+')')
print('product of two cat maps (entropy %.3f) with s -> 4s (rate %.3f): entropy > rate, F = s, stable set {s=0} is closed and nowhere dense'%(2*np.log((3+5**.5)/2),np.log(4)))
# attracting heteroclinic cycle (May-Leonard): every recurrent orbit is an equilibrium with a growing direction, entropy 0, open basin
al,be=.8,1.5                                # growth 1-al>0, contraction 1-be<0; attracting iff al+be>2
f=lambda t,z:[z[i]*(1-z[i]-al*z[(i+1)%3]-be*z[(i+2)%3]) for i in range(3)]
g=lambda t,l:(lambda e:[1-e[i]-al*e[(i+1)%3]-be*e[(i+2)%3] for i in range(3)])(np.exp(np.minimum(l,2)))   # logarithmic variables
D=[]
for _ in range(40):
    s=solve_ivp(g,(0,600),np.log(rng.uniform(.05,1,3)),rtol=1e-8,atol=1e-8); D.append(np.exp(np.sort(s.y[:,s.t>300],0)[0]).max())
J=lambda z:np.array([[(np.array(f(0,z+1e-6*e))-np.array(f(0,z-1e-6*e)))[i]/2e-6 for e in np.eye(3)] for i in range(3)])
print('heteroclinic cycle: 40 random starts: largest later value of the smallest coordinate for t>300 = %.1e'%max(D),'; eigenvalues at (1,0,0):',np.round(np.sort(np.linalg.eigvals(J(np.array([1.,0,0]))).real),3)); assert max(D)<1e-6
# maximum functional: positivity at ONE maximum point is not sufficient
F=lambda a,b:max(a,b); e=1e-2; al_=.4*e
print('F = max(a,b), v=(1,-1), z=(0,0): F(z+%.0e v)-F(z)=%+.1e ; at G=(-%.0e,0): F(G+%.0e v)-F(G)=%+.1e'%(al_,F(al_,-al_)-F(0,0),e,al_,F(-e+al_,-al_)-F(-e,0)))
# planar example of the report: no growth at 0
print('planar example: linearization at 0 is the zero matrix, so no direction grows and (D1) fails; basin contains {x<0}')
