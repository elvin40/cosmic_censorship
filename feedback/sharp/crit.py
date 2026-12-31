"""Trapped surface criterion (Christodoulou 1991; An-Lim arXiv:2005.04090, Theorem 1.1): 2(m2-m1)/r2 > E(d), d=r2/r1-1, E=d/(1+d)^2 (log(1/(2d))+5-d); weaker form of An-Lim Theorem 1.2: 9d/2 (needs flat data inside, not satisfied here; printed for scale).
On outgoing cones of the two echoing solutions (inside and smooth exterior) and of the k-family with naked exteriors: max ratio over r1<r2, d<=1/2, for theta -> (1+e)theta, and the smallest e with ratio 1."""
import os,sys;H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H+'/../second',H+'/../examples']
import numpy as np
from scipy.integrate import solve_ivp,cumulative_trapezoid as ct
from scipy.optimize import brentq
def ratio(x,th,e=0.,dm=.5):
    """x grid (log spaced), theta. returns max ratio, d, r1, max mu"""
    t2=((1+e)*th)**2;l=np.log(x);L=t2[0]/2+ct(t2,l,initial=0);g=np.exp(L);gb=(x[0]+ct(g*x,l,initial=0))/x;mu=1-gb/g;m=x*mu/2;best=(0,0,0)
    for k in range(1,len(x)):
        d=x[k:]/x[:-k]-1
        if d.min()>dm: break
        E=d/(1+d)**2*(np.log(1/(2*d))+5-d);q=2*(m[k:]-m[:-k])/x[k:]/E;q[d>dm]=0;i=q.argmax()
        if q[i]>best[0]: best=(q[i],d[i],x[i])
    return best+(mu.max(),)
def ec(x,th):
    f=lambda e:ratio(x,th,e)[0]-1
    e=.02
    while f(e)<0:
        e*=1.5
        if e>6: return np.inf
    if not np.isfinite(f(e)): return np.inf
    return brentq(f,e/1.5,e,xtol=1e-3) if e>.02 else 0.
X=np.geomspace(1e-2,30,700)
if __name__=='__main__':
    os.chdir(H+'/../second')
    from load import load,sample
    import exterior
    for f in ('sol/thr_two.npz','sol/second_K48.npz'):
        s,u=load(f);xi=np.geomspace(1e-2,.99,90);h,ph,G,B=sample(s,u,xi);w,L=exterior.ext(s,u,etam=1e2,rtol=1e-8);R=[]
        for i in range(0,s.nt,max(1,s.nt//10)):
            xo=np.array([np.exp(y[4,i]) for _,y in L]);to=np.array([(y[0]-y[1])[i] for _,y in L]);th=np.interp(X,np.r_[xi,xo],np.r_[(h-ph)[i],to]);a=ratio(X,th);R.append(a+(ec(X,th),))
        R=np.array(R);print(f,w,'phases',len(R),'\n max ratio by phase',R[:,0].round(3),'\n d at max',R[:,1].round(2),'\n r1/r_C',R[:,2].round(2),'\n max mu',R[:,3].round(3),'\n e needed',R[:,4].round(2),flush=True)
    for k2 in (.05,.1,.2,.3,.33):
        k=k2**.5
        F=lambda s,y:[1-k2-((y[1]+k)**2+1-k2)*y[0],k/y[0]*(k*y[1]-1)+((y[1]+k)**2-1-k2)*y[1]]
        ev=lambda s,y:y[0]+1e-4;ev.terminal=True;S=solve_ivp(F,(np.log(1e-3),5),[-500.,k*1e-3],events=ev,rtol=1e-9,atol=1e-11);sc=S.t[-1]
        for a1 in np.r_[0,-np.geomspace(.01,30,60)]:
            b=1e-4;kp=k2/(1-k2);T=solve_ivp(F,(sc,sc+12),[b,1/k+a1*b**kp],rtol=1e-9,atol=1e-11,events=(lambda s,y:abs(y[1])-50))
            if abs(T.y[1,-1]+k)<.05 and abs(T.y[0,-1]-1)<.05:
                x=np.exp(np.r_[S.t,T.t[1:]]-sc);th=np.interp(np.log(X),np.log(x),np.r_[S.y[1],T.y[1,1:]]);r=ratio(X,th);print('k^2=%.2f a1=%.3f ratio %.3f d %.2f r1 %.2f max mu %.3f e needed %.2f'%(k2,a1,*r,ec(X,th)),flush=True);break
