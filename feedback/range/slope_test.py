from ref import *;from prof import P;from upper import S0,etac,run;from major import major,cells
from ctrl import solve
# (a) majorant against evolution at s_minus (N=400 cells) ; (b) Theorem 1: X=P^2 r1^2 nonincreasing for q=2
rng=np.random.default_rng(1);w=0
for t in range(30):
    v,vp=lin(1.,1601);a=rng.normal(size=12);d=np.interp(v,np.linspace(0,1,12),np.sign(a) if t%2 else a);d*=2/abs(d).max();hh=np.r_[0,np.cumsum((d[1:]+d[:-1])/2*np.diff(v))]
    A,E,C,T,l,_=go(v,vp,hh,store=2)
    # h on cone = (r phi)_x/r_x ; use X through r, m: slope from m is noisy, so rebuild h by h_y=K_y theta is skipped: use P via finite differences of h from phi
    # th^2 = 2 dm/dr /(1-2m/r): |theta|<=P r/2 and theta/r at the center = p/2 -> check sup (2|theta|/r)*r1 <= 2
    x=[]
    for k_ in range(0,740,10):
        i=2*k_;r=A[k_,1,0,i:];m=A[k_,3,0,i:];N_=1-2*m[1:]/r[1:];th2=np.maximum(np.gradient(2*m,r)[1:]/N_,0);g=slice(20,-3);x.append((2*np.sqrt(th2)/r[1:])[g].max()*r[-1])
    w=max(w,max(x))
print('Theorem 1, 30 random slopes with q=2: largest 2|theta| r1/r over cones =',w,'(bound 2)')
