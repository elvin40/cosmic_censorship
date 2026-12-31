"""(i) large diamonds by continuation in eta1; (ii) outgoing cone of the center point eta=1: area density D and expansion at equal affine parameter and equal initial direction, g_eps against Kasner."""
import numpy as np,warnings;warnings.filterwarnings('ignore')
import diamond as dm
from diamond import *
def solve_edge(e,e0,e1s,n=28):
    th=np.pi/2*(1-np.cos(np.pi*(np.arange(n)+.5)/n))/2;out={};G=None
    for e1 in e1s:
        P=[];Q=[]
        for i,t in enumerate(th):
            F=lambda q:np.array(cone(e0,q[0],t,e))-np.array(cone(e1,q[0],q[1],e))
            g=G[i] if G is not None else [((e0**3+e1**3)/2)**(1/3),t];q,inf,ier,_=fsolve(F,g,xtol=1e-13,full_output=True);r,z=cone(e0,q[0],t,e);P.append((q[0],r,z,np.abs(F(q)).max()));Q.append(q)
        G=np.array(Q) if G is None else np.array(Q);out[e1]=np.array(P)
    return out
_edge=dm.edge
if __name__=='__main__':
    e1s=np.round(np.exp(np.linspace(np.log(.9),np.log(.02),45)),5);T={}
    for e in (0.,.1,.3,.6,1.,2.):
        E=solve_edge(e,1.,e1s);row=[]
        for e1 in e1s:
            dm.edge=lambda a,b,c,n,E=E:(np.pi/2*(1-np.cos(np.pi*(np.arange(n)+.5)/n))/2,E[c]);a,res=dm.area(e,1.,e1,28);row.append(a/np.pi/((1-e1**3)/3)**2 if res<1e-9 else np.nan)
        T[e]=np.array(row)
    print('eta1, A/(pi tau^2) for eps=0,.1,.3,.6,1,2');[print(e1,' '.join('%.7f'%T[e][i] for e in T)) for i,e1 in enumerate(e1s) if i%4==0]
    d=np.array([(T[e]-T[0.])/e**2 for e in T if e]);print('min over eta1 of [A(eps)-A(0)]/eps^2/(pi tau^2), per eps',np.nanmin(d,1),'unresolved',np.isnan(d).sum(1))
    # (ii)
    for e in (.1,.3,1.):
        W={}
        for q in (0.,e):
            for t in np.pi/2*np.array([.02,.1,.2,.35,.5,.65,.8,.9,.98]):
                hs=1-np.linspace(0,1,41)[1:-1]**1.*.98;D=[];S=[]
                for h in hs:
                    c=lambda tt:np.array(cone(1.,h,tt,q));dt=1e-4;r,z=c(t);dr,dz=(c(t+dt)-c(t-dt))/2/dt
                    G=h**4+q*q*r**4;H=h*h+q*q*r*r;A=q*r*r*h*h*(r*r-h*h)/H;pp=H/G*A*A+r*r*h*h*G/H;D.append(np.sqrt(np.sqrt(r*r*h*h*dz*dz+pp*G*dr*dr)/np.sin(t)))
                    s_,c_=np.sin(t),np.cos(t);y=h+(1-h)*x_;S.append((1-h)*(w_*np.array([(b**4+q*q*cone(1.,b,t,q)[0]**4)/np.sqrt(s_*s_+c_*c_*b**6) for b in y])).sum())
                W[q,t]=np.array(S),np.array(D)
        print('eps',e)
        for t in sorted({k[1] for k in W}):
            (s0,D0),(s1,D1)=W[0.,t],W[e,t];s=np.linspace(.05,.98,9)*min(s0[-1],s1[-1]);f=lambda a,b:np.interp(s,a,b);from scipy.interpolate import CubicSpline as CS
            a,b=CS(np.r_[0,s0],np.r_[0,D0]),CS(np.r_[0,s1],np.r_[0,D1]);print('  angle %.2f'%(t*2/np.pi),'(D_eps-D_0)/eps^2/s',np.round((b(s)-a(s))/e**2/s,5),'theta0(end) %.2f'%(2*a(s,1)/a(s))[-1])
