"""Majorant system (RANGE.md Section 2.3). Upper sums on cells; every factor replaced by its largest value on the cell. Returns True if a finite discrete supersolution exists up to the last label."""
import numpy as np,numba as nb,sys
from prof import P
@nb.njit(cache=True,fastmath=False)
def major(H0,h):
    n=len(H0);H=H0.copy();K=np.zeros(n);Kc=0.
    for i in range(n):
        Hn=H.copy();Kn=K.copy();ok=False
        for it in range(200):
            # quantities on the time cell, from the values at its end
            Pi=0.;km=0.;s2=0.;ln=0.;df=0.
            Hm=np.zeros(n);Km=np.zeros(n)
            for j in range(i,n):
                km=max(km,Kn[j]);l=np.exp(-km);Pi=max(Pi,Hn[j]*np.exp(Kn[j]))
                ru=(j-i+1)*h;rl=l*(j-i-1)*h
                if j-i>=2:
                    s=0.
                    for q in range(i,j+1):
                        A=(q-i+1)*h;B=max(j-q-1,0)*h;s+=Hn[q]*A/(A+l*B)
                    s*=h
                    t=min(s,.5*Pi*ru);tr=min(.5*Pi,t/rl)
                else: t=.5*Pi*ru;tr=.5*Pi
                s2+=t*t*h
                E=Pi*Pi*ru*ru/12;er=Pi*Pi*ru/12              # E and E/r
                if rl>0: E=min(E,s2/rl);er=min(er,E/rl)
                a=np.expm1(E);om=a/E if E>0 else 1.
                ln+=h*om*(min(Pi*Pi*ru/12,er));nu=np.exp(ln)
                Ky=nu*om*er
                src=max(3*Ky*tr,nu*(1+a)*t*tr*tr)
                Km[j]=K[j]+h*Ky;Hm[j]=H[j]+h*(Ky*Hn[j]+src)
            d=0.
            for j in range(i,n):
                if not (Km[j]<20 and Hm[j]<1e6): return False,K,H
                d=max(d,Km[j]-Kn[j],(Hm[j]-Hn[j])/(1e-9+Hn[j]))
            if d<=0: ok=True;break
            for j in range(i,n): Kn[j]=max(Kn[j],Km[j]+1e-10);Hn[j]=max(Hn[j],Hm[j]*(1+1e-10)+1e-12)
        if not ok: return False,K,H
        K=Kn;H=Hn
    return True,K,H
B2=dict(linear=0.,pulse=40.,pair=30.,packet=60.,step=80.)   # upper bounds of sup|h''| (checked in check.py)
def cells(name,hp,R,n):
    x=np.linspace(0,R,n*20+1);f=abs(hp(x));B=B2[name];return np.array([f[20*i:20*i+21].max() for i in range(n)])+B*R/n/40   # |h'| <= sample + B*(distance to the nearest sample), B >= sup|h''|
def smax(n_,n,lo=0,hi=None,tol=2e-3):
    R,h,hp=P[n_];c=cells(n_,hp,R,n);lo,hi=.2/(R*c.max()),6/(R*c.max())*4
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if major(m*c,R/n)[0]: lo=m
        else: hi=m
    return lo
if __name__=='__main__':
    for n in ([sys.argv[1]] if len(sys.argv)>1 else P):
        print(n,[(N,round(smax(n,N),4)) for N in (100,200,400)],flush=True)
