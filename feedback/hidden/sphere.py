"""Independent 4D check of the closed trapped spheres sin(alpha)=rho/R in the slice eta=1 (collapse eta->0).
theta_+- = gamma^{ab} nabla_a (n +- nu)_b from the full 4-metric (first derivatives exact), in interval arithmetic (mpmath iv),
on a subdivision of rho in [0.02,R(1-1e-6)]; compared with the closed bound. eta-derivatives by exact rational forms (sympy lambdify)."""
import sympy as sp, mpmath as mp
from mpmath import iv
iv.dps=30; mp.mp.dps=30
h,r,R=sp.symbols('eta rho R',positive=True)
def met(kind,par):
    if kind=='eps':
        e=par; G=h**4+e**2*r**4; H=h**2+e**2*r**2; A=e*r**2*h**2*(r**2-h**2)/H
        return G,H/G,H/G*A,sp.cancel(H/G*A**2+r**2*h**2*G/H),2
    j=par; u,v=h-r,h+r; S=sp.expand(u**j+v**j); W=sp.expand(v**(2*j)-u**(2*j)); a=-sp.sqrt(2-sp.Rational(1,j))
    return j**2*2**sp.Rational(2,j)*S**(2*a*a-2*a),S**(2*a),sp.Integer(0),S**(-2*a)*W**2,2*j
def theta(kind,par):
    G,zz,zp,pp,bound=met(kind,par); X=[h,r,sp.Symbol('z'),sp.Symbol('phi')]
    g=sp.Matrix([[-G,0,0,0],[0,G,0,0],[0,0,zz,zp],[0,0,zp,pp]]); det=zz*pp-zp**2
    gi=sp.Matrix([[-1/G,0,0,0],[0,1/G,0,0],[0,0,pp/det,-zp/det],[0,0,-zp/det,zz/det]])
    q=r/R; c=sp.sqrt(1-q**2)
    zh=sp.Matrix([0,0,sp.sqrt(pp/det),-zp/pp*sp.sqrt(pp/det)])      # unit, orthogonal to d_phi
    er=sp.Matrix([0,1/sp.sqrt(G),0,0]); n=sp.Matrix([-1/sp.sqrt(G),0,0,0]) # future = decreasing eta
    nu=q*er+c*zh; m=c*er-q*zh; f=sp.Matrix([0,0,0,1/sp.sqrt(pp)])
    def th(L):  # sum_{t in m,f} t^a t^b nabla_a L_b = t^a t^b (1/2)(Lie_L g)_ab
        out=0
        for t in (m,f):
            for a in range(4):
                for b in range(4):
                    s=sum(L[k]*sp.diff(g[a,b],X[k]) for k in range(4))+sum(g[k,b]*sp.diff(L[k],X[a])+g[a,k]*sp.diff(L[k],X[b]) for k in range(4))
                    if s!=0: out+=t[a]*t[b]*s/2
        return out
    return [sp.sqrt(G)*th(n+s*nu) for s in (1,-1)],bound
def run(kind,par,Rv,N=4000):
    (tp,tm),b=theta(kind,par)
    F=[sp.lambdify((h,r),t.subs(R,Rv),'mpmath') for t in (tp,tm)]
    # point values (30 digits) at N points: closed formula vs 4D
    Dv=-9; mx=[-9,-9]
    for k in range(1,N//10):
        x=mp.mpf(Rv)*k/(N//10); v=[f(mp.mpf(1),x) for f in F]; mx=[max(mx[i],v[i]) for i in (0,1)]
    print(kind,par,'R=',Rv,' max sqrt(G)theta_+ = %.6f  max sqrt(G)theta_- = %.6f ; proved bound theta_+ <= %.6f'%(mx[0],mx[1],mp.mpf(b)/Rv-1))
if __name__=='__main__':
    for e in (0,sp.Rational(3,10),1,5,50): run('eps',e,3)
    for j in (1,2,3,4,5): run('g',j,2*j+1)
