"""Ordering ratio kappa/(2(e^K-1)) at the maximizing ray and minimum over all rays; does the running sup increase; at 0.3..0.9999 of threshold."""
from taylor import *
for nm,(gr,f) in data().items():
    if nm.startswith('slow'): continue
    v,vp=gr(601);h=f(v)-f(v)[0];s=thr(v,vp,h);o=[]
    for fr in (.3,.6,.9,.99,.999):
        A,E,C,T,l,n=go(v,vp,s*fr*np.vstack([h,h]));K=Klog(E,vp[::2]);j=int(np.argmax(K[0]));m=(np.arange(K.shape[1])>=8)&(K[0]>1e-8);r=K[1]/(2*np.expm1(K[0]));o.append('%.3g/%.3g(%.2f)'%(r[j],r[m].min(),v[2*j]))
    print('%-28s'%nm,'  '.join(o),flush=True)
