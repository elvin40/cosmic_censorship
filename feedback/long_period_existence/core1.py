"""Slow motion of the core. usage: core1.py
Frozen core: sigma(W-1+g)=1+g-aW theta, theta_y=sigma-theta, [log(1+a)]_y=theta^2-a, [log W]_y=a-1 (y=log X, X=x/rho_c, g=dlog rho_c/ds).
First order in g'=dg/ds: h=s+log x+C0+D(X;g)+g' h1, D=F-y -> 0 at infinity, and
  D_g = (W-1+g) s1 + W1(sigma+a theta) + W(a1 theta + a theta1),  theta1_y=s1-theta1, l1_y=2 theta theta1-a1, a1=(1+a)l1, w1_y=a1, W1=W w1, regular center, w1=0 at the center (definition of rho_c).
Writes: size and decay of the response; min of W-1+g; comparison with the stored solutions at order 0 and 1, no fitted number."""
import sys,os; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../solution_6',D+'/../plateau_asymptotics']
import numpy as np; from solver import load; from seed import clock
from scipy.integrate import solve_ivp; from scipy.interpolate import make_interp_spline as mis, UnivariateSpline; from functools import lru_cache
ST={'4':'../cone_long_period/st/s4C','5':'../solution_6/st/s5C','6A':'../solution_6/st/s6A','6B':'../solution_6/st/s6B','7':'../solution_6/st/b7'}
Y0,Y1=-8.,40.
def base(g,y,u):
    th,la,lw=u[:3]; a=np.expm1(la); W=np.exp(lw); return th,a,W,(1+g-a*W*th)/(W-1+g)
@lru_cache(None)
def frozen(g,sign=1):
    s=1+g; X=np.exp(Y0); th=s/(1-g)*X/2; a=th*th/3; u=[th,a,np.log(1-g)+a/2-Y0,0.]
    def f(y,u): th,a,W,sg=base(g,y,u); return [sg-th,th*th-a,a-1,sg-(y>0)]
    r=solve_ivp(f,(Y0,Y1),u,method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True); assert r.success; return r.sol
def DD(g,y):                                                                   # F-y with limit 0 at infinity (for y>0: minus the remaining integral)
    q=frozen(g); I=lambda y:q(y)[3]-0.; return I(y)+np.where(y<0,0,0)-I(Y1)
@lru_cache(None)
def response(g,e=1e-4):
    yy=np.linspace(Y0,Y1,9601); dg=(DD(g+e,yy)-DD(g-e,yy))/(2*e); G=mis(yy,dg,k=5); q=frozen(g)
    def f(y,u):
        th,a,W,sg=base(g,y,q(y)); t1,l1,w1=u; a1=(1+a)*l1; W1=W*w1; s1=(G(y)-W1*(sg+a*th)-W*(a1*th+a*t1))/(W-1+g); return [s1-t1,2*th*t1-a1,a1]
    X=np.exp(Y0); c=(G(Y0))*X/(1-g); t=c/2; th=(1+g)/(1-g)*X/2
    r=solve_ivp(f,(Y0,Y1),[t,2*th*t/3*1.,th*t/3],method='DOP853',rtol=1e-9,atol=1e-13,dense_output=True); assert r.success; return r.sol,G
def prof01(g,y): u=frozen(g)(y); th,a,W,_=base(g,y,u); v=response(g)[0](y); return th,a,W,v[0],(1+a)*v[1],W*v[2]
def track(nm):
    s,h,H=load(D+'/'+ST[nm]); sg,lz,v=clock(s,h,H); t=sg*H; rc=np.exp(lz)/2; lg=np.log(rc); g=mis(t[:-1],lg[:-1],k=7).derivative() if 0 else None
    n=2400; tt=np.linspace(0,H,n,endpoint=False); L=np.interp(tt,t,lg); f=np.fft.fftfreq(n,1/n)
    hh=s.at(h,tt/H); th=[];a=[];B=[]
    for q in np.array_split(hh,20): x,G,b=s.o.fields(q); th.append(x);a.append(G/b-1);B.append(b)
    th,a,B=map(np.concatenate,(th,a,B)); lr=mis(t,lg,k=5)(tt); return s,H,tt,np.exp(lr),th,a,B
def fld(s,row,x): E=s.o.ev(x); return E@row
if __name__=='__main__':
    print("response of the frozen core (units of g'); tail fit |theta1| ~ X^{-z} y^m, z=(1+g)/(2g)")
    for g in (.08,.1,.15,.2,.25,.3,.4,.5,.6,.7,.8):
        y=np.linspace(Y0,30,8000); th,a,W,t1,a1,W1=prof01(g,y); i=y>-3; z=(1+g)/(2*g); o=[]
        for c in (3,5,7,9,12,16):
            q=abs(y-c)<.6; v=abs(t1[q]).max(); o.append('%.2f'%(v*np.exp(z*c)/c**2) if v>1e-8 else '-')
        print('  g %.2f k %.2f min(W-1+g) %.4f = %.3f g | max|theta1| %.3f max|a1| %.3f max|W1| %.3f | |theta1| X^z/y^2 at y=3,5,7,9,12,16: %s'%(g,(1+g)/(1-g),(W-1+g).min(),(W-1+g).min()/g,abs(t1).max(),abs(a1).max(),abs(W1[i]).max(),' '.join(o)))
    GG=(.55,.5,.45,.4,.35,.3,.27,.25,.23,.2); tab={}
    for nm in ST:
        s,H,t,rc,th,a,B=track(nm); n=len(t); dt=t[1]; lam=np.ones(n); df=np.zeros(n)
        for i in range(n):
            X=s.x/rc[i]; q=np.where((X>2.5)&(s.x<.999))[0]; d=abs(th[i,q]**2-1)+abs(a[i,q]-1); w=q[d.argmin()] if len(q) else -1; lam[i]=B[i,w]/s.x[w]; df[i]=d.min() if len(q) else 9
        G=1-B[:,0]/rc/lam; w=max(3,int(.15/dt)); G3=np.r_[G,G,G]; x=np.arange(-w,w+1)*dt; gp=np.array([np.polyfit(x,G3[i-w:i+w+1],3)[2] for i in range(n,2*n)])/lam     # local cubic fit, window 0.15
        gpp=np.gradient(gp,dt)/lam; ok=(df<.05)&(gp<0)&(gp>-.3)&(lam<3)
        print('solution',nm,'H %.4f'%H)
        for g0 in GG:
            c=[i for i in range(n) if ok[i] and (G[i]-g0)*(G[(i+1)%n]-g0)<=0]
            if not c: continue
            i=c[-1]; X=s.x/rc[i]; m=(X>1e-3)&(X<4); y=np.log(X[m]); T,A,W,t1,a1,W1=prof01(round(G[i],6),y); e=np.sign(th[i,np.argmin(abs(X-.5))]); r0=np.r_[e*th[i,m]-T,a[i,m]-A]; u=np.r_[t1,a1]; r1=r0-gp[i]*u; tab[nm,g0]=(H,gp[i],abs(r0).max(),abs(r1).max())
            print("  g %.3f lam %.3f g' %.4f H g' %.3f H^2 g'' %+.2f | largest error of (theta,a) on X<4: frozen %.4f, with the first order term %.4f, ratio %.2f ; x H %.2f ; x H^2 %.2f | g' from least squares on the field %.4f"%(G[i],lam[i],gp[i],gp[i]*H,gpp[i]*H*H,abs(r0).max(),abs(r1).max(),abs(r1).max()/abs(r0).max(),abs(r0).max()*H,abs(r1).max()*H*H,(u@r0)/(u@u)),flush=True)
