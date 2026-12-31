import sys; sys.argv=[sys.argv[0]]; sys.path.insert(1,'../echoing')
from trap import *; import per
u=np.load('st/rising_C4.npz')['u']; K=20; P=2*np.exp(u[-1])
D=.02; n=int(round(P/D)); d=P/n; U=np.arange(n)*2/n; w=np.pi*np.arange(1,2*K,2); S=per.march(np.cos(np.outer(U,w))@u[:K]+np.sin(np.outer(U,w))@u[K:2*K],P,L=P+62)
Kc=np.log(2*S['RV'][:,0])+np.arange(S['m']+1)*d; V=np.arange(S['m']+1)*d; r=np.gradient(Kc,d)
for a in (18,30,45,60): j=(V>a)&(V<a+P); print('per.py window from %d: rate min %.5f mean %.5f'%(a,r[j].min(),r[j].mean()),flush=True)
for i in (0.,.5):
    sp,xm,m=data(u,True,i); xm=min(xm,1.5)
    for N,f,e in ((3201,.3,.01),(6401,.3,.01),(9601,.3,.01)): v,vp=clus(xm,N,1.,e,f); A,E,C,T,last,n=go(v,vp,sp(v),trap=True); print('evolution phase',i,N,'trapped: label %.5f r %.6f (t=%.2f) center label %.4f err %.0e'%(v[int(T[1])],T[2],-np.log(T[2]),v[int(T[0])],T[5]) if np.isfinite(T[0]) else 'none: last center label %.5f max mu %.4f err %.0e'%(v[max(last,0)],np.nanmax(C[:,4]),np.nanmax(C[:,8])),flush=True)
