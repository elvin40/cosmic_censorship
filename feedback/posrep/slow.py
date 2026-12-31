"""As kick.py; outer field = slow logarithmic ramp of slope x from distance d0 to D outside the critical ray. Prints kappa*eps^(1-2gamma) at rays V for +x and -x, and the odd/even ratio."""
from kick import *
def ramp(v,x,d0,D):
    z=np.maximum(v-VC-.05,0.);return x*.5*np.log((1+(z/d0)**2)/(1+(z/D)**2))
def grid(N,R,eps=2e-4,f=.8): return clus(R,N,VC,eps,f)
def core(v,vp):
    m=np.searchsorted(v,3.45);m-=1-m%2;return th(v[:m],vp[:m],f0(v[:m]),1.12,1.135)
if __name__=='__main__':
    N,x,d0,D=int(sys.argv[1]),*map(float,sys.argv[2:5]);R=VC+3*D;v,vp=grid(N,R);q=v[::2];sc=core(v,vp);print('N',N,'x',x,'D',D,'s_c %.12f'%sc,'v0 cells',np.sum(v<VC))
    J=[int(np.argmin(abs(q-VC-z))) for z in (.03*D,.1*D,.3*D,D,2.5*D)];print('V-VC',np.round(q[J]-VC,2),'offset h(V)',np.round(ramp(q[J],x,d0,D),2))
    for m in range(2,37):
        e=10**(-m/4.);o=[]
        for y in (x,-x):
            r=kap(v,vp,f0(v)+ramp(v,y,d0,D),sc,e);o.append(r)
        if None in o: print('  %.1e singular'%e,[r is not None for r in o]);continue
        a,b=(np.array([r[1][j] for j in J]) for r in o);w=e**.252*(q[J]-VC)**2
        print('  %.1e'%e,'K',np.round(o[0][0][J],3),'+x',np.round(a*w,2),'-x',np.round(b*w,2),'odd/even',np.round((a-b)/(a+b),3),'cerr %.0e'%o[0][2],'raw min %.2e'%min(a.min(),b.min()),flush=True)
