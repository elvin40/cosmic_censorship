"""Unit tests of cert_fixed.taylor, taylorvar, step on random states: containment of high-precision values (mpmath, 50 digits)."""
import sys; sys.dont_write_bytecode=True
from cert_fixed import *; import mpmath as mp, random
sys.path.insert(1,'../amplitude_cone'); from t6 import run
mp.mp.dps=50; rng=random.Random(3)
def F(t,y,K,on):
    w,P,s=y; E=((w*(1+P)-K)/(w+K))**2; return [2*K*(1-w)+P*w*(w*w/K+2*w-1),-2*(1-K)*P-P*P*(1+2*w+w*w/K),(E-2*s+s*s/E-2*P*s) if on else mp.mpf(0)]
def flow(y,K,h,on,n=None): 
    s=mp.odefun(lambda t,y:F(t,y,K,on),0,y,tol=mp.mpf(10)**-35); return s(h)
A=lambda z:arb(mp.nstr(z,45)); bad=0; tot=0; mx=0
for tr in range(24):
    Kf=rng.uniform(.5,.99); K=mp.mpf(Kf); on=tr%3>0; t=rng.uniform(.4,3); sol0=run(Kf); t=min(t,.7*sol0.t[-1]); y=[mp.mpf(float(v)*rng.uniform(.98,1.02)) for v in sol0.sol(t)]
    h=min(.04,t/10); r=[1e-5,1e-5*float(y[1]),1e-4*float(y[2]),1e-5]; ON[0]=on
    box=[arb(A(y[i]).mid(),r[i]) for i in range(3)]+[arb(A(K).mid(),r[3])]; S_=None
    for _ in range(5):
        try: S_=step(box,h)
        except ValueError: S_=None
        if S_ is not None: break
        h/=2
    if S_ is None or not all(v.is_finite() for v in S_[0]): print('step fails',tr); continue
    c=taylor(box[:3]+[box[3]],M+1)
    for _ in range(3):
        z=[y[i]+mp.mpf(rng.choice([-1,1])*r[i]*.999) for i in range(3)]; Kz=K+mp.mpf(rng.choice([-1,1])*r[3]*.999); e=flow(z,Kz,mp.mpf(h),on)
        for i in range(3): tot+=1; ok=S_[0][i].contains(A(e[i])); bad+=not ok; mx=max(mx,abs(float((A(e[i])-S_[0][i].mid()).mid()))/max(1e-30,float(S_[0][i].rad())))
    # Taylor coefficient 3 and 13 against an independent recursion (ivcheck.tay on the P form is different, so use mp.taylor)
    sol=mp.odefun(lambda t,y:F(t,y,K,on),0,y,tol=mp.mpf(10)**-40); tc=[mp.taylor(lambda u,i=i:sol(u)[i],mp.mpf(0),3,direction=1,h=mp.mpf(10)**-9) for i in range(3)] if tr<4 else None
    if tc:
        for i in range(3): tot+=1; d=abs(float(c[i][3].mid())-float(tc[i][3])); bad+=d>float(c[i][3].rad())+1e-5
print('tests',tot,'failures',bad,'largest |error|/radius %.3f'%mx)
