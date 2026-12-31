from lines import *
R,f,ex=B['echo3']
for N in (801,1601,3201):
    v,vp=lin(R,N);h=f(v);t=thr(v,vp,h,1e-6);print(N,'thr',t)
    for x in (.9,.99,.999,1.001,1.05,1.1):
        o=go(v,vp,x*t*h);A,E,C,T,l,m=o;q=one(v,vp,x*t*h);print('  ',x,'last',v[max(l,0)],'n',m,'res',np.nanmax(C[:,8]),'max mu',np.nanmax(C[:,4]),'K',Klog(E,vp[::2])[0].max(),q[0],q[3])
