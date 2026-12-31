"""Where is the fine-grid residual of KN/137 located? Uses the run with fixed rates, n=8,10,12."""
from ident import *
sd=137; r=np.random.default_rng(10**6+sd); a=r.uniform(.35,1.9); k=(a,r.uniform(.35,1.9)); S={n:Solver(n,True) for n in (6,8,10,12)}
c,_=seedB(S[6],np.random.default_rng(sd),True); c,h=S[6].newton(c,it=60,stall=12,extra=KPin(S[6],k)); prev=6
for n in (8,10,12):
    c=lift(S[prev],S[n],c); prev=n; c,h=S[n].newton(c,it=60 if n>8 else 40,stall=15 if n>8 else 10,extra=KPin(S[n],k)); np.save(f'cand137_{n}.npy',c)
    rr=np.linspace(.003,1,160); t=np.linspace(0,np.pi,181); R,T=np.meshgrid(rr,t,indexing='ij'); x,z=(R*np.sin(T)).ravel(),(R*np.cos(T)).ravel(); J=S[n].B.jets(x,z)@c; g=full(J); e=np.linalg.eigvalsh(g); d=np.linalg.det(g); Rc=np.abs(ricci_all(J)).max(1); V=g[:,0,0]
    I,Jj,_=IJ(J); A=np.sqrt(np.abs(I)/6); bad=Rc>.1
    print('n',n,'points with |Ric|>0.1:',bad.sum(),'of',len(x),'|y| range',(np.round([np.hypot(x,z)[bad].min(),np.hypot(x,z)[bad].max()],3) if bad.any() else ''),'z range',np.round([z[bad].min(),z[bad].max()],3) if bad.any() else '','rho max',np.round(x[bad].max(),3) if bad.any() else '')
    i=np.argmax(Rc); print('  worst',Rc[i],'at rho %.3f z %.3f'%(x[i],z[i]),'V %.3f det %.3e eig'%(V[i],d[i]),e[i],'wrong signature points',((e[:,0]>=0)|(e[:,1]<=0)).sum(),'det range',d.min(),d.max())
    for lo,hi in ((0,.3),(.3,.5),(.5,.7),(.7,.85),(.85,1.01)):
        q=(np.hypot(x,z)>=lo)&(np.hypot(x,z)<hi); print('  |y| in',lo,hi,'max|Ric| %.1e median %.1e; curvature max %.2g; V max %.2g'%(Rc[q].max(),np.median(Rc[q]),A[q].max(),V[q].max()))
    zz=np.linspace(-1,1,41); U=S[n].B.jets(0*zz,zz)@c; I,_,V=IJ(U); print('  axis V',np.round(V[::4],3),'\n  axis curvature',np.round((np.sqrt(np.abs(I)/6))[::4],3))
