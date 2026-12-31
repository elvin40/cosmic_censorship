"""Exteriors that are NOT self-similar, over the self-similar cone data (zeta=-k, a=k^2, theta=1/k on C).
Unknown: delta=theta-theta_ss(s) on ingoing rays; s=log(r/r_C), t=-log r_C. Exact difference form, so rounding near C is relative to delta.
data delta(t0,s)=A s^m g(s). Prediction: m>kap -> exterior returns to the self-similar one and traps at its s; m<kap -> it does not return."""
import json, numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from smooth_ext import run, series
from mpmath import mp, mpf
mp.dps=50
Z=json.load(open('../counting/smooth_zeros.json'))
def background(K):
    p,e,d=run(mpf(K)); k=float(mp.sqrt(mpf(K))); q=1-k*k
    # start at rho0 from the series, integrate in s: theta=X/rho=H, a, W=(1-q rho); a from (log W)_s=a-1
    rho0=mpf('0.02'); w=series(mpf(K),60)
    r0=float(rho0); H0=float(mp.polyval(w[::-1],rho0))/k
    # s(rho): ds=rho dL=drho/(1-rho N)
    from mpmath import quad
    s0=float(quad(lambda r:1/(1-r*(1+2*mp.polyval(w[::-1],r)+mp.polyval(w[::-1],r)**2/mpf(K))),[0,rho0]))
    f=lambda s,y:[1-y[0]*(1+2*k*y[1]+y[1]**2),((k/q)*(k*y[1]-1)+y[0]*y[1]*(y[1]**2+2*k*y[1]-1))/y[0]]
    ev=lambda s,y:abs(y[1])-40; ev.terminal=True
    o=solve_ivp(f,[s0,5],[r0,H0],rtol=1e-12,atol=1e-13,method='DOP853',events=ev,dense_output=True)
    rs=np.linspace(1e-9,r0,200); W=lambda r:np.array([float(mp.polyval(w[::-1],mpf(x))) for x in r])
    ws=W(rs); inv=1/(1-rs*(1+2*ws+ws**2/k**2)); ss=np.concatenate([[rs[0]],rs[0]+np.cumsum((inv[1:]+inv[:-1])/2*np.diff(rs))]); ss*=s0/ss[-1]
    s2=np.linspace(s0,o.t[-1],4000)[1:]; y=o.sol(s2)
    S=np.concatenate([[0],ss,s2]); R=np.concatenate([[0],rs,y[0]]); H=np.concatenate([[1/k],ws/k,y[1]])
    Hs=lambda s:np.where(s<s0,0,0)
    sp=CubicSpline(S,H); rp=CubicSpline(S,R); 
    dH=lambda s:np.where(np.interp(s,S,R)<1e-3,sp(np.maximum(s,1e-3),1),((k/q)*(k*sp(s)-1)+rp(s)*sp(s)*(sp(s)**2+2*k*sp(s)-1))/np.maximum(rp(s),1e-12))
    # a from the self-similar relation: 1-W=q rho -> (a-1) W = -q rho_s ; zeta from W(a th+zeta)=(1-W) th_s
    def bg(s):
        r=rp(s);h=sp(s);W=1-q*r; a=1-q*(1-r*(1+2*k*h+h*h))/W; z=(1-W)*dH(s)/W-a*h
        return h,a,z,W,dH(s)
    return k,q,S[-1],bg
def evolve(k,q,smax,bg,A,m,T=30,n=500,g=lambda s:np.cos(3*s),smin=1e-7):
    s=np.concatenate([np.geomspace(smin,0.05,n//2),np.linspace(0.05,min(.9*smax,.6),n//2+1)[1:]]); de=A*s**m*g(s); t=0;hist=[]
    def solve(s,de):
        h,a,z,W,dh=bg(np.minimum(s,smax*0.999999)); N=len(s); da=np.zeros(N);dz=np.zeros(N);lw=np.zeros(N)
        def rhs(i,x,y,zz): # difference ODE in s for (da,dzeta,dlogW)
            th=h[i]+de[i]; return (1+a[i]+x)*(th*th-a[i]-x)-(1+a[i])*(h[i]**2-a[i]), -(a[i]+x)*(z[i]+y)-th+a[i]*z[i]+h[i], x
        x=y=l=0.; x,y,l=(2*(1+a[0])*h[0]*de[0]*s[0]/(m+1),-de[0]*s[0]/(m+1),0.)
        da[0],dz[0]=x,y
        for i in range(1,N):
            hh=s[i]-s[i-1]; k1=rhs(i-1,x,y,l); k2=rhs(i,x+hh*k1[0],y+hh*k1[1],l)
            x+=hh*(k1[0]+k2[0])/2; y+=hh*(k1[1]+k2[1])/2; l+=hh*(k1[2]+k2[2])/2; da[i],dz[i],lw[i]=x,y,l
            if a[i]+x>150 or not np.isfinite(x): return i,None
        Wn=W*np.exp(lw); return N,(Wn,Wn*((a+da)*(h+de)+z+dz)-W*(a*h+z)-dh*(W-Wn)*1.0,a+da)
    trap=None; dt=0.01
    while t<T:
        N,o=solve(s,de)
        if o is None:
            trap=s[N]; s=s[:N-1];de=de[:N-1]; 
            hist.append((t,trap)); continue
        Wn,f,_=o; s1=s+dt/2*(1-Wn); d1=de+dt/2*f
        N,o=solve(s1,d1)
        if o is None: trap=s[N]; s=s[:N-1];de=de[:N-1]; hist.append((t,trap)); continue
        Wn,f,_=o; s=s+dt*(1-Wn); de=de+dt*f; t+=dt
        keep=s<smax*0.99999; s,de=s[keep],de[keep]
        if len(s)<50 or s[0]>2e-3: break
        j=np.argmin(abs(s-0.1)); 
        if round(t/dt)%100==0: hist.append((t,'d(.1)=%.2e'%np.interp(0.5*smax,s,de)))
    return t,hist
if __name__=='__main__':
    for n in (1,2,3):
        K=float(Z[str(n)]); kap=K/(1-K); k,q,smax,bg=background(Z[str(n)]); 
        for i,sv in enumerate((.02,.3*smax,.7*smax)):   # consistency: background solves (a)_s=(1+a)(theta^2-a), zeta_s=-a zeta-theta
            e=1e-4;u=bg(np.array([sv-e,sv,sv+e])); 
            if i==0: res=0
            res=max(res,abs((u[1][2]-u[1][0])/2/e-(1+u[1][1])*(u[0][1]**2-u[1][1])),abs((u[2][2]-u[2][0])/2/e+u[1][1]*u[2][1]+u[0][1]))
        print('n=%d kappa %.4f s_trap(ss) ~ %.5f, background residual %.1e'%(n,kap,smax,res),flush=True)
        for A,m in ((1,n+1),(-1,n+1),(5,n+1.5),(-5,n+1.5),(1e-3,kap-.4),(-1e-3,kap-.4)):
            t,h=evolve(k,q,smax,bg,A,m)
            d=[x for x in h if isinstance(x[1],str)]; tr=[x for x in h if not isinstance(x[1],str)]
            print('  A=%g m=%.3f %s: delta at 0.5 s_trap: %s | %d stops at a>150 before the background trap value, last t %.2f s %s | end t %.2f'%(A,m,'>kappa' if m>kap else '<kappa',[x[1][6:]for x in d[::2]][:9],len(tr),tr[-1][0] if tr else -1,'%.5f'%tr[-1][1] if tr else None,t),flush=True)
