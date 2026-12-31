"""(1) |C3| = 2|kT| d_i^4/(|d1d2d3| |K| R), R=circumradius of (z1,z2,z3);  (2) polarized axisymmetric class, ray on the axis: azimuthal mean."""
from cubic import *
import sympy as sp
x,y,X,Y,d1,d2=sp.symbols('x y X Y d1 d2');ps_=lambda s,S:S/s
T=d2*ps_(x-y,X-Y)*ps_(y,Y)+d1*ps_(x-y,X-Y)*ps_(x,X)-(d1+d2)*ps_(x,X)*ps_(y,Y)
print("tree identity:",sp.simplify(T-(X*y-x*Y)*(d1*X+d2*Y)/(x*y*(x-y))))
rng=np.random.default_rng(1);w=0
for _ in range(300):
    hs=[1,1,-1] if rng.random()<.5 else [1,-1,-1]; hs=list(rng.permutation(hs))
    while True:
        th=rng.uniform(.2,2.8,3);f=rng.uniform(0,6.28,3);sg=rng.choice([1,-1],3);rho=10**rng.uniform(-1,1,3)
        rho[2]=-(sg[0]*rho[0]*(1-np.cos(th[0]))+sg[1]*rho[1]*(1-np.cos(th[1])))/(sg[2]*(1-np.cos(th[2])))
        if .1<rho[2]<10: break
    ps,es=zip(*[wv(rho[i],th[i],f[i],sg[i],hs[i]) for i in range(3)]);al,k,H,inv,R=solve(ps,[np.outer(e,e) for e in es]);c=rate(al,k,H,inv)
    d,z,hel,ph=tree(ps,es);i=[j for j in range(3) if hel[j]!=np.sign(sum(hel))][0]
    a,b,cc=abs(z[0]-z[1]),abs(z[1]-z[2]),abs(z[0]-z[2]);ar=abs(((z[0]-z[2]).conj()*(z[1]-z[2])).imag)/2;Rc=a*b*cc/4/ar
    w=max(w,abs(abs(c)/(2*abs(k[-1][0])*d[i]**4/abs(np.prod(d))/abs((d*z).sum())/Rc)-1))
print("max relative deviation of |C3| formula, 300 samples:",w)
def axis(rho,th,sg,n):
    s=0;g=2*np.pi*np.arange(n)/n
    for f1 in g:
        for f2 in g:
            q=[];A=[]
            for r,t,f,si in zip(rho,th,(0,f1,f2),sg):
                p,e=wv(r,t,f,si,1);q.append(p);A.append(np.outer(e,e).real)
            s+=rate(*solve(q,A)[:4])
    return s/n**2
for rho,th,sg in [((1.,3.),(1.,.35),(1,1)),((1.,3.),(1.,.35),(1,-1)),((1.,10.),(1.2,.5),(1,1)),((.1,2.),(1.,.6),(1,1))]:
    t3=2.2; D=sg[0]*rho[0]*(1-np.cos(th[0]))+sg[1]*rho[1]*(1-np.cos(th[1])); r3=abs(D)/(1-np.cos(t3)); s3=-int(np.sign(D))
    print("axis: rho",rho+(round(r3,4),),"D",[round(r*(1-np.cos(t)),4) for r,t in zip(rho+(r3,),th+(t3,))],"signs",sg+(s3,),"mean C3 (n=16,24):",[np.round(axis(rho+(r3,),th+(t3,),sg+(s3,),n),6) for n in(16,24)])
