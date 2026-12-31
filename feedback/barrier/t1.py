from gen import *; import time
for n,d,X in ((480,.04,12),(480,.025,12),(480,.02,12),(960,.025,12)):
    t=time.time(); b=Bg(thr(n),P0,X=X,d=d,every=4*n//480); G=b.G; h=G.cum(b.wt(b.t0)); E=G.cum(np.exp(-(G.xi-1.5)**2)); r=G.D@(G.rhs(h+1e-30j*E)[0].imag*1e30); q=b.L(b.t0)@np.exp(-(G.xi-1.5)**2)
    print('generator check: max',abs(r).max(),'diff',abs(q-r)[:3],abs(q-r)[3:-5].max())
    for q,e in zip(b.map(.6,(0.,1.)),(0,1)): print(n,d,X,'eps',e,rates(q,b.H,7)[0],flush=True)
    print('<a>',b.amean(),'time',time.time()-t,flush=True)
