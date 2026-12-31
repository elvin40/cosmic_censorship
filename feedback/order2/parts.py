"""Parts of D_h(f)=I at arrival: source, I-term, b-term (3.7), and with the square form (3.9): square term, c-term. Minimum of the partial sums over all rays, relative to the source part."""
import sys;sys.path[:0]=['../order_proof','../review_scan']
import numpy as np,red,two
R=3.;N=401;v=np.linspace(0,R,N);rng=np.random.default_rng(0)
print('data  s/s*  field | at v=3: K, I/source, I-term/source, b-term/source | over rays: min I/src, min (src+I-term)/src, min b-term/src, min interior I(y,v)/max I(.,v)')
for nm,f0 in red.FAM.items():
    f=f0(v);s0=two.thr(v,f)
    for x in (.5,.9,.99,.999):
        for g,fx in (('h',x*s0*f),('rand',np.cos(np.outer(v,np.arange(1,9)))@rng.normal(size=8))):
            K,I,P,KK,II=red.run(v,x*s0*f,fx,red.E0,True);j=np.arange(20,N);s=P[0][j]
            m=np.min(np.where(np.arange(N)[:,None]<=np.arange(N),II,0)[:,j].min(0)/np.maximum(II[:,j].max(0),1e-300))
            print('%-6s %.3f %-4s| %.2f %8.3f %8.3f %8.3f | %.3f %.3f %8.3f %.3f'%(nm,x,g,K[-1],I[-1]/s[-1],P[1,-1]/s[-1],P[2,-1]/s[-1],(I[j]/s).min(),((s+P[1][j])/s).min(),(P[2][j]/s).min(),m),flush=True)
