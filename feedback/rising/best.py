"""checks of rising naked interiors of finite smoothness: field(k,P,width)"""
import sys; sys.argv=[sys.argv[0]]; sys.path.insert(1,'../echoing')
from trap import *; from nakedrise import field; import per
for k,P,sm in ((1.3,13.,.6),(1.3,11.,.6)):
    u=field(k,P,sm)
    for nt in (96,144,192):
        s=G(12,nt,True); q=s.info(u); print(k,P,'nt',nt,'<a> %.5f e %.4f rate min %.5f max %.4f a in [%.4f,%.4f] c %.3f'%(q['am'],q['am']/(1-q['am']),q['rmin'],q['rmax'],q['amin'],q['amax'],q['c']),flush=True)
    for nt,e0,rt,n1 in ((128,.004,1e-8,12),(160,.01,1e-9,14)):
        w,E=ext(G(12,nt,True),u,e0,rtol=rt,n1=n1); m=[(1-y[3]/y[2]).max() for _,y in E]; y=E[-1][1]; print('  exterior nt',nt,w,'max mu %.4f, max mu on future cone %.4f'%(max(m),m[-1]),'eta %.1e'%E[-1][0],flush=True)
    for D in (.03,.02):                                   # independent interior code (exactly periodic march of ECHOING.md 4.1)
        n=int(round(P/D)); d=P/n; U=np.arange(n)*d/(P/2); K=12; w=np.pi*np.arange(1,24,2); S=per.march(np.cos(np.outer(U,w))@u[:K]+np.sin(np.outer(U,w))@u[K:24],P,L=2*P+20)
        if S is None: print('  per.py: no interior'); continue
        Kc=np.log(2*S['RV'][:,0])+np.arange(S['m']+1)*d; V=np.arange(S['m']+1)*d; r=np.gradient(Kc,d); j=(V>P+14)&(V<2*P+14); c=per.cone(S); print('  per.py step %.3f: rate min %.5f mean %.5f max %.4f <a> %.5f'%(d,r[j].min(),r[j].mean(),r[j].max(),c['a'].mean()),flush=True)
    for i in (0.,.25,.5,.75):
        sp,xm,m=data(u,True,i); xm=min(xm,1.5)
        for N in (1601,3201): v,vp=clus(xm,N,1.,1e-3); A,E,C,T,last,n=go(v,vp,sp(v),trap=True); print('  evolution phase',i,N,'trapped: label %.5f r %.5f center label %.4f err %.0e'%(v[int(T[1])],T[2],v[int(T[0])],T[5]) if np.isfinite(T[0]) else 'none: last center label %.5f max mu %.4f'%(v[max(last,0)],np.nanmax(C[:,4])),flush=True)
