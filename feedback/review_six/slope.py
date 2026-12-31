"""exponent of e^-K on the critical ray, as the slope of K over whole half echoes (factor 100.15 in 1-s/s*), ref.py"""
import sys;sys.path.insert(0,'../refcode')
from crit import *
for nm,(R,f) in {'pulse':(4.5,lambda v:v*np.exp(-((v-1.2)/.35)**2)),'pair':(5.2,lambda v:np.exp(-((v-1)/.3)**2)-.55*np.exp(-((v-2.2)/.5)**2))}.items():
    c,G=cray(R,f)
    for N in (801,1601):
        v,vp=G(1e-9)(N);h=f(v);t=thr(v,vp,h);y=v[::2];k=lambda e:Klog(go(v,vp,t*(1-e)*h)[1],vp[::2])[0]
        V=y[int(np.argmax(k(1e-13)[:-2]))];o=[]
        for a in (10**-1.5,1e-2,10**-2.5):
            q=[np.interp(V,y,k(a/100.15**j)) for j in range(4)];o.append(np.diff(q)/np.log(100.15))
        print(nm,N,'V %.5f'%V,'slopes per half echo, starts 10^-1.5,-2,-2.5:',np.round(o,4).tolist(),flush=True)
