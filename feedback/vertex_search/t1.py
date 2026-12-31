from vs import *; import time
KAS=cone(4/3,1/3,0.75*1.6,3*1.6)
for tw in (False,True):
    for nm,f in (('Kasner',KAS),('flat',FLAT)):
        for n in (4,6,8,10,12):
            S=Solver(n,tw); c=S.fit(f); t=time.time(); A,b=S.system(c); s=np.linalg.svd(A,compute_uv=False)
            print(tw,nm,n,'dof',S.B.N,'merit %.1e'%S.merit(c),'small sv',' '.join('%.1e'%v for v in s[-9:]),'%.2fs'%(time.time()-t),flush=True)
rng=np.random.default_rng(1)
for tw in (False,True):
    S=Solver(6,tw); c0=S.fit(KAS)
    for a in (.03,.1):
        t=time.time(); c,h=S.newton(c0+a*rng.normal(size=S.B.N)*(1+0*c0),verbose=False,it=60); print(tw,a,'merit',['%.1e'%v for v in h],'fine %.1e'%S.fine(c),'%.1fs'%(time.time()-t))
