"""Transmission T(z), reflection R(z) for the l=0 field on the RN interior: Phi'=p e^{-zs}G, G'=p e^{zs}Phi in s,
p=-lam0(rho)/rho, rho'=lam0(rho), rho(s=0)=midpoint; RK4 in y, rho=rm+(rp-rm)/(1+e^y)."""
import numpy as np, json
from numba import njit
from scipy.optimize import root
def rn(e): d=np.sqrt(1-e*e); return 1+d,1-d,d/(1+d)**2,d/(1-d)**2
@njit(cache=True)
def TR(zr,zi,rp,rm,Y,n):
    z=complex(zr,zi); D=rp-rm; kp=D/(2*rp*rp); km=D/(2*rm*rm); h=2*Y/n
    def rhs(y,P,G):
        E=1/(1+np.exp(y)); E1=1/(1+np.exp(-y)); a=rm+D*E
        # s(y) in closed form: s = -[a + ln(rp-a)/(2kp) - ln(a-rm)/(2km)] (sign: s increases as rho decreases)
        s=-( -a - np.log(E1)/(2*kp) + np.log(E)/(2*km) )*1.0
        s=a+np.log(E1)/(2*kp)-np.log(E)/(2*km)
        p=D*E*E1/a                     # p ds/dy = (-d rho/dy)/rho
        ez=np.exp(z*s); return p*G/ez,p*ez*P
    P=1+0j;G=0j;y=-Y
    for i in range(n):
        a1,b1=rhs(y,P,G);a2,b2=rhs(y+h/2,P+h/2*a1,G+h/2*b1);a3,b3=rhs(y+h/2,P+h/2*a2,G+h/2*b2);a4,b4=rhs(y+h,P+h*a3,G+h*b3)
        P+=h/6*(a1+2*a2+2*a3+a4);G+=h/6*(b1+2*b2+2*b3+b4);y+=h
    return P,G
def tr(z,e,Y=36.,n=12000): z=complex(z); rp,rm,_,_=rn(e); return TR(z.real,z.imag,rp,rm,Y,n)
if __name__=='__main__':
    out={}
    for e in (.6,.8,.9,.95,.99,.999):
        rp,rm,kp,km=rn(e); T,R=tr(0,e); L=np.log(rp/rm); assert abs(T-np.cosh(L))+abs(R-np.sinh(L))<1e-8
        om=np.linspace(0,12*km,241); q=np.array([tr(1j*w,e) for w in om]); aT,aR=abs(q).T
        th=-np.polyfit(om[(aR<1e-2)&(aR>1e-9)],np.log(aR[(aR<1e-2)&(aR>1e-9)]),1)[0] if ((aR<1e-2)&(aR>1e-9)).sum()>4 else None
        dT=abs(tr(1j*2*km,e)[0]-tr(1j*2*km,e,n=24000)[0])
        lim=min(2*kp,2*km); zs=set()
        for a in np.linspace(-.97,-.05,9)*lim:
            for b in np.linspace(0,8*km,14):
                g=lambda x:(lambda t:[t.real,t.imag])(tr(complex(max(min(x[0],1),-lim*.999),x[1]),e,n=4000)[0])
                S=root(g,[a,b],tol=1e-8)
                if np.hypot(*S.fun)<1e-5 and -.99*lim<S.x[0]<0: zs.add((round(S.x[0]/km,3),round(abs(S.x[1])/km,3)))
        out[e]=dict(kp=kp,km=km,two_kp_over_km=2*kp/km,T0=T.real,flux_err=float(max(abs(aT**2-aR**2-1))),conv=dT,min_absT=float(aT.min()),
            R_samples=[(round(w/km,2),float('%.3g'%x)) for w,x in zip(om[::20],aR[::20])],minR_interior=float(min(aR[1:])),decay_rate_R_times_km=None if th is None else th*km,
            zeros_T_over_km=sorted(zs,reverse=True)[:6])
        print(e,out[e],flush=True); json.dump(out,open('linear.json','w'))
