"""Upper end. Criterion (T): xi=2(m2-m1)>= r2*eta_c(r1/r2), 1/e<r1/r2<1, with s h regular on [0,r1] by the majorant system. For s in [s_k,s_{k+1}]: xi >= M2(s_k)-M1(s_{k+1})."""
import numpy as np,sys
from prof import P
from major import major,cells
S0=dict(linear=2.97081,pulse=1.128446,pair=1.200941,packet=.825784,step=1.454778)
def cum(f,x): return np.r_[0,np.cumsum((f[1:]+f[:-1])/2*np.diff(x))]
def etac(t): return -t*np.log(t)-(1-t)*np.log(1-t)+(1-t)*np.log(np.e-1)
def rin(n,s,lo,hi):
    R,h,hp=P[n]
    while hi-lo>.004*hi:
        m=(lo+hi)/2
        if major(s*cells(n,hp,m,160),m/160)[0]: lo=m
        else: hi=m
    return lo
def run(n,smax,step=1.02,inner=True):
    R,h,hp=P[n];x=np.unique(np.r_[0,np.geomspace(R*1e-7,R,3000),np.linspace(0,R,6001)]);H=h(x)
    ph=np.r_[H[0],cum(H-H[0],x)[1:]/x[1:]+H[0]];th=H-ph;A=cum(np.r_[0,th[1:]**2/x[1:]],x)
    def M(s):
        a=s*s*A;d=np.diff(a);w=np.diff(x);q=np.where(d>1e-8,-np.expm1(-d)/np.where(d>1e-8,d,1),1-d/2)*w   # exact for A linear on the cell; I=int_0^r exp(-(a(r)-a))
        I=np.zeros(len(x));E=np.exp(-d)
        for i in range(len(d)): I[i+1]=I[i]*E[i]+q[i]
        return x-I
    s=S0[n];rows=[];hi=R;m0=M(s);u=np.unique(np.linspace(1,len(x)-1,900).astype(int))
    while s<smax*S0[n]:
        s1=s*step;m1=M(s1);ri=rin(n,s1,1e-9*R,hi) if inner else R;hi=min(R,ri*1.01)
        r1=x[u][:,None];r2=x[u][None,:];t=r1/r2;ok=(t<1)&(t>1/np.e)&(r1<=ri);best=0;b=(0,0)
        with np.errstate(all='ignore'): Q=np.where(ok,(m0[u][None,:]-m1[u][:,None])/r2/etac(t),0)
        k=np.unravel_index(np.nanargmax(Q),Q.shape);rows.append((s/S0[n],Q[k],x[u][k[0]],x[u][k[1]],ri));s=s1;m0=m1
    return np.array(rows)
if __name__=='__main__':
    for n in (sys.argv[2:] or P):
        q=run(n,float(sys.argv[1]));ok=q[:,1]>=1.002;f=np.flatnonzero(np.diff(np.r_[0,ok.astype(int),0]))
        print(n,'intervals of s/s* where (T) holds:',[(round(q[a,0],3),round(q[b-1,0]*1.02,1)) for a,b in zip(f[::2],f[1::2])],'max ratio %.3f at s/s*=%.2f'%(q[:,1].max(),q[q[:,1].argmax(),0]))
        for i in list(f[::2])[:3]+[len(q)-1]: 
            if i<len(q): print('    s/s* %.3f ratio %.3f r1 %.4g r2 %.4g regular up to r=%.4g'%tuple(q[i]),flush=True)
