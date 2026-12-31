"""Section 4.4: J''=4alJ-(1-2al)+2al sin^2 g, J(0)=0, J'(0)=1. Need J'>0 on (0,pi/2) and 2 al J(pi/2) > 1/2-al. Interval evaluation (mpmath.iv) on al in [0.153,0.5]."""
from mpmath import iv,mp
iv.dps=30
iv.cosh=lambda x:(iv.exp(x)+iv.exp(-x))/2
iv.sinh=lambda x:(iv.exp(x)-iv.exp(-x))/2
def J(a,g):
    w=2*iv.sqrt(a); h=(1-3*a)/(4*a); c=a/(4+w*w); return h+c*iv.cos(2*g)-(h+c)*iv.cosh(w*g)+iv.sinh(w*g)/w
def D(a,g):
    w=2*iv.sqrt(a); h=(1-3*a)/(4*a); c=a/(4+w*w); return -2*c*iv.sin(2*g)-(h+c)*w*iv.sinh(w*g)+iv.cosh(w*g)
n=2000; ok=True; mn=1e9
for i in range(n):
    a=iv.mpf([.153+.347*i/n-1e-15,.153+.347*(i+1)/n+1e-15]); v=2*a*J(a,iv.pi/2)-(iv.mpf(1)/2-a); mn=min(mn,float(v.a)); ok&=v.a>0
print('2alJ(pi/2)-(1/2-al)>0:',ok,'lower bound',mn)
# J'>0
ok=True; mn=1e9
for i in range(70):
    a=iv.mpf([.153+.347*i/70-1e-15,.153+.347*(i+1)/70+1e-15])
    for j in range(80):
        g=iv.mpf([1.5708*j/80-1e-15,1.5708*(j+1)/80+1e-15]); v=D(a,g); mn=min(mn,float(v.a)); ok&=v.a>0
print("J'>0:",ok,'lower bound',mn)
# J solves the ODE (check)
mp.dps=30; a=mp.mpf('.2'); w=2*mp.sqrt(a); h=(1-3*a)/(4*a); c=a/(4+w*w); f=lambda g:h+c*mp.cos(2*g)-(h+c)*mp.cosh(w*g)+mp.sinh(w*g)/w
print('ODE residual',mp.nstr(mp.diff(f,1,2)-(4*a*f(1)-(1-2*a)+2*a*mp.sin(1)**2),3),'J(0)',f(0),"J'(0)",mp.nstr(mp.diff(f,0),10))
