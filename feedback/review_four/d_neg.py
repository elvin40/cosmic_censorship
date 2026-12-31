"""Interior labels: where are the negative W_n(y,v), and are they resolved? Size relative to the value at arrival W_n(v,v)."""
from d_series import *
fs={'pulse':lambda x:x*np.exp(-((x-.4)/.12)**2)}
for q in range(3): c=np.random.default_rng(100+q).normal(size=10);fs['rand%d'%q]=lambda x,c=c:sum(a*np.cos(np.pi*(k+1)*x)/(1+k)**.5 for k,a in enumerate(c))
for n,f in fs.items():
    for N in (121,241,481):
        v,vp=lin(1.,N);h=f(v);h*=thr(v,vp,h);w,wc,KK=W(v,vp,h,13);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];g=(j>=i+3)&(j>=N//12)&(i>0)&(wc[1]>1e-3*wc[1].max())[None]
        R=np.where(g[:,None],w/np.maximum(abs(wc),1e-300)[None],9)[:,2:];o=[]
        for m in (2,3,5,8,12): q=np.unravel_index(R[:,m-2].argmin(),R[:,m-2].shape);o.append('n=%d %.1e at (%.3f,%.3f)'%(m,R[q[0],m-2,q[1]],v[2*q[0]],v[q[1]]))
        print(n,N,'min W_n(y,v)/W_n(v,v):',' ; '.join(o),flush=True)
