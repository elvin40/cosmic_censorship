"""Response of K to an instantaneous extra mass at the center (cone 0): smoothed over rho. ORDER2.md 3.2: jump I=1/(N r^2), S=nu*int(I/nu), dK=I+aS/r, dh=theta*dK, g=exp int th^2dr/r, nu=mean g, N=nu/g, a=1/N-1.
omega(v)=dK(v,v)*v^2: 1 for h=0. Equations and scheme of review_four/s4.py with an initial K."""
import re,sys,json,numpy as np,numba as nb
_s=open('<repo>/feedback/review_four/s4.py').read().split("if __name__")[0]
_s=_s.replace("def run(v,vp,H,sh=False,store=True,hs=False):","def runK(v,vp,H,K0,sh=False,store=True,hs=False):").replace("K=np.zeros((M,N));Kc=","K=K0.copy();Kc=").replace("def ok(v,vp,h): return run(v,vp,h[None],False,False)[3]==-1","def ok(v,vp,h): return runK(v,vp,h[None],np.zeros((1,len(v))),False,False)[3]==-1")
open('s4k.py','w').write(_s) if __name__=='__main__' else None
from s4k import runK,thr,ok
def grid(N,eps,R=1.,f=.5):
    x=np.linspace(0,1,N);F=lambda t:(1-f)*t/R+f*np.arcsinh(t/eps)/np.arcsinh(R/eps);lo=np.zeros(N);hi=np.full(N,R)
    for _ in range(100): m=(lo+hi)/2;k=F(m)<x;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    v=hi;v[0]=0;v[-1]=R;return v,1/((1-f)/R+f/np.arcsinh(R/eps)/np.hypot(v,eps))/(N-1)
def cumt(f,vp):  # 4th order
    g=f*vp;c=np.zeros_like(g);c[1]=(9*g[0]+19*g[1]-5*g[2]+g[3])/24;c[-1]=(9*g[-1]+19*g[-2]-5*g[-3]+g[-4])/24
    c[2:-1]=(13*(g[1:-2]+g[2:-1])-g[:-3]-g[3:])/24;return np.cumsum(c)
def omega(v,vp,h,rho):
    th=h-np.r_[h[0],cumt(h,vp)[1:]/v[1:]];V=v.copy();V[0]=1;g=np.exp(cumt(th*th/V,vp));nu=np.r_[1,cumt(g,vp)[1:]/v[1:]];a=g/nu-1
    I=v/(v*v+rho*rho)**1.5*g/nu;q=I+a/V*nu*cumt(I/nu,vp);K0=np.array([0*v,q])
    KK,SS,Kc,c=runK(v,vp,np.array([h,th*q]),K0,False,False)
    return Kc[1]*v*v,Kc[0],c
if __name__=='__main__':
    for N in (201,401,801):
        v,vp=grid(N,.01)
        print(N,'flat',omega(v,vp,0*v,.01)[0][[N//8*2,N-1]])
        for nm,f in dict(v=lambda v:v,ramp=lambda v:np.tanh((v-.6)/.1),pulse=lambda v:np.exp(-((v-.7)/.1)**2),sn=lambda v:np.sin(20*v)*np.exp(-((v-.7)/.15)**2)).items():
            h=f(v);s=thr(v,vp,h,1e-7);out=[]
            for a in (.3,.7,.9,.99):
                o,K,c=omega(v,vp,a*s*h,.01);m=(v>.05);i=np.argmin(np.where(m,o,9));out.append((a,'V',round(o[-1],4),'min',round(o[i],4),round(v[i],3),'K',round(K[i],3)))
            print(N,nm,round(s,4),out,flush=True)
