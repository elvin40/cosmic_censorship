# checks for S1_VACUUM.md. Part 1: homogeneity of the Bondi-Sachs hierarchy in cells. Part 2: exponents.
# Part 3: Raychaudhuri bound d*int|chi|^2 <= 8. Part 4: energy and lifetime of incoming null geodesics in the photon rocket.
import sys; sys.path.insert(0,'../s1_scri')
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
v,d,k=sp.symbols('v d k',positive=True); h=sp.Rational(1,2)
eth=(v/d)**h; N=v/d; sig=v; du=d                      # cell units: news = (v/d) n', shear = v n', eth ~ inverse cell angle
P={4:N/d,3:eth*N}; scale=lambda n:v**(sp.Rational(n,2)-3)*d**sp.Rational(n,2)
assert sp.simplify(scale(4)*P[4])==1 and sp.simplify(scale(3)*P[3])==1
for n in (2,1,0):
    lin=du*eth*P[n+1]; quad=du*sig*(P[n+2]); assert sp.simplify(lin/quad)==1; P[n]=lin; assert sp.simplify(scale(n)*lin)==1
# commuted: also the scale factor equals s^2 lambda^(2-n) v^(n-5), s^2=v d, lambda=(v/d)^(1/2)
for n in range(5): assert sp.simplify(v*d*(v/d)**(sp.Rational(2-n)/2)*v**(n-5)/scale(n))==1
print('1. linear and quadratic terms of the hierarchy have equal weight in cells: ok')
p=sp.simplify((k+1)/2+(k-5)/10); assert sp.simplify(p-3*k/5)==0; print('2. exponent p_k =',p)
rng=np.random.default_rng(0); m=0
for _ in range(300):
    n=4000; u=np.linspace(0,1,n+1); q=abs(sum(rng.normal()*np.cos(rng.uniform(0,60)*u+rng.uniform(0,6)) for _ in range(4)))**2
    q*=10**rng.uniform(-1,2)/np.mean(q); a,b=1.,-10**rng.uniform(-6,-1)
    H=1/n; hist=[a]
    for i in range(n): b-=.5*q[i]*a*H; a+=b*H; hist.append(a)
    hist=np.array(hist); z=np.argmax(hist<=0) if (hist<=0).any() else n
    L=u[z]; mid=z//2; m=max(m,L*q[:mid].sum()*H)
print(f'3. max of d*int_first_half |chi|^2 over 300 random shears: {m:.3f} (bound 8)'); assert m<=8
from rocket_rays import rhs,start,fields,et
print('4. rocket: c, impact angle factor, affine length reached/c, E_end/E_start, max E/E_start, null error')
for c in (20,50,100):
    for b in (.1,.3,1,3,10):   # b=0 meets the center of the body, where the script for retarded time has round-off
        al=b*(2/c)/(c/2); Y0=start(c,al); Lmax=20*c
        s=solve_ivp(rhs,[0,Lmax],Y0,rtol=1e-10,atol=1e-12,method='DOP853',max_step=c/100)
        E=-s.y[3]; x,p=s.y[:3,-1],s.y[3:,-1]; H_,_,kk,_=fields(x); pu=et@p
        print(c,b,round(s.t[-1]/c,2),round(E[-1]/E[0],4),round(E.max()/E[0],4),f'{abs(p@pu-2*H_*(kk@p)**2)/E[0]**2:.1e}',flush=True)
print('4b. fine steps through the body: c, b, min r/R0(tau) on the ray, max E/E0, min E/E0, deflection of the direction, E_end/E0')
from rocket_rays import tauret,wl
def ratio(x):
    tau=tauret(x); y,u,e,a,n=wl(tau); return -(et@u)@(x-y)*np.exp(n)
for c in (20,50,100):
    for b in (.3,1,3):
        al=b*(2/c)/(c/2); Y=start(c,al); l0=c/2-2
        s=solve_ivp(rhs,[0,l0],Y,rtol=1e-10,atol=1e-12,method='DOP853',max_step=c/200)
        f=solve_ivp(rhs,[l0,l0+4],s.y[:,-1],rtol=1e-10,atol=1e-12,method='DOP853',max_step=.05/c)
        g=solve_ivp(rhs,[l0+4,20*c],f.y[:,-1],rtol=1e-10,atol=1e-12,method='DOP853',max_step=c/100)
        E=np.r_[-s.y[3],-f.y[3],-g.y[3]]/-Y[3]; q=min(ratio(x) for x in f.y[:3].T)
        ang=lambda P:np.arctan2(P[4],-P[5]); print(c,b,round(q,3),round(E.max(),4),round(E.min(),4),f'{ang(g.y[:,-1])-ang(Y):.2e}',round(E[-1],4),flush=True)
