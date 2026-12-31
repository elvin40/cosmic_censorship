"""Checks with feedback/refcode/ref.py (4th order, independent of review_scan/dn.py): (1) K_c(y) near threshold: S per period and largest decrease; (2) exponent of e^-K on the critical ray; (3) race t_y against s_y. args: line N"""
import sys;sys.path.insert(0,'../refcode')
from crit import *
F={'pulse':(4.5,lambda v:v*np.exp(-((v-1.2)/.35)**2)),'pair':(5.2,lambda v:np.exp(-((v-1)/.3)**2)-.55*np.exp(-((v-2.2)/.5)**2))}
nm,N=sys.argv[1],int(sys.argv[2]);R,f=F[nm];c,G=cray(R,f)
v,vp=G(1e-9)(N);h=f(v);t=thr(v,vp,h);E=go(v,vp,t*(1-1e-13)*h)[1];K=Klog(E,vp[::2])[0];y=v[::2];V=y[int(np.argmax(K[:-2]))]
print(nm,N,'threshold %.12f critical ray %.7f'%(t,V))
g=(y<V)&(V-y>3e-4);L=-np.log(V-y[g]);S=np.gradient(K[g],L)
for k in range(8):
    q=(L>=k)&(L<k+1)
    if q.any(): print('  -log(V-y) in [%d,%d]: min S %.3f max S %.3f'%(k,k+1,S[q].min(),S[q].max()))
q=L>1.5;k=K[g][q];print('  largest decrease of K_c for -log(V-y)>1.5: %.3f'%max(k[i]-k[i:].min() for i in range(len(k))))
es=10.**-np.arange(1.5,10.01,.25);Kv=[]
for e in es: E=go(v,vp,t*(1-e)*h)[1];Kv.append(np.interp(V,y,Klog(E,vp[::2])[0]))
Kv=np.array(Kv);x=-np.log(es);W=2*np.pi/(3.4454524/2/.37397)
for a in (3,4,5):
    m=(es<10.**-a*1.01)&(es>1e-9);M=np.c_[x,x*0+1,np.cos(W*x),np.sin(W*x)][m];p,r=np.linalg.lstsq(M,Kv[m],rcond=None)[:2];print('  exponent on critical ray, 1e-9..1e-%d: %.4f rms %.1e'%(a,p[0],np.sqrt(r[0]/m.sum()) if len(r) else 0))
n0=int(np.argmin(abs(v-V)))
for d in 10**-np.arange(.4,2.5,.3):
    i=int(np.argmin(abs(v-(V-d))));i-=i%2;sy=thr(v[:i+1],vp[:i+1],h[:i+1])
    ep=sy/t-1
    if ep<1e-11: break
    def hit(z):
        T=go(v,vp,t*(1+z)*h,trap=True)[3];return np.isfinite(T[0]) and T[0]<=i,T
    lo,hi=np.log(ep)-8,np.log(ep*(1-1e-6));ok,T=hit(np.exp(hi))
    if not ok: print('  V-y %.4f s_y/s0-1 %.2e: no trapped sphere resolved before s_y'%(V-v[i],ep));continue
    for _ in range(25):
        m=(lo+hi)/2
        if hit(np.exp(m))[0]: hi=m
        else: lo=m
    T=hit(np.exp(hi))[1];print('  V-y %.4f s_y/s0-1 %.2e rho %.3f trapped ray (v-V)/(V-y) %.2f'%(V-v[i],ep,np.exp(hi)/ep,(v[int(T[1])]-V)/(V-v[i])),flush=True)
