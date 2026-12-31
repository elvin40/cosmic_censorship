"""Net shear flux through invariant sections of the past cone N of g_eps=F(eps,0) (eps=0: Kasner (-1,2,2)/3).
f_vac = 1/2 [ <|chi^|^2>/<trchi/2>^2 - <|chib^|^2>/<trchib/2>^2 ], < > = area mean; chi for the outgoing normal L. Homothety: f_vac does not depend on scale. Uses exact/cone_eps.py for N."""
import os,sys; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../exact'); sys.argv=['x']
import numpy as np, inspect, cone_eps as ce, window as wi
src=inspect.getsource(ce.theta).replace("def theta(","def th2(").replace("out.append((th,tr,s2,","cl=np.array([[K1(L,e1,e1,de),K1(L,e1,e2,0*de)],[K1(L,e1,e2,0*de),K1(L,e2,e2,0*de)]]); ML=hi@cl; tL=np.trace(ML); sL=np.trace(ML@ML)-tL*tL/2; out.append((th,tr,s2,tL,sL,")
ns=dict(vars(ce)); exec(src,ns); th2=ns['th2']
def rep(ep,h,T,y,name):
    o=th2(ep,y,*h); th,tr,s2,tL,sL=o[:5]; ar=o[7]; w=lambda q:np.trapezoid(q*ar,T)/np.trapezoid(ar,T); a=w(sL)/(w(tL)/2)**2; b=w(s2)/(w(tr)/2)**2
    print('eps %.1f %-10s min trchi %.3f (check against theta: %.0e) mean trchi %.3f mean trchib %.3f | normalized |chi^|^2 %.4f |chib^|^2 %.4f | f_vac %.4f'%(ep,name,tL.min(),abs(tL-th).max(),w(tL),w(tr),a,b,(a-b)/2),flush=True)
for N in (120,240):
    print('N',N)
    for ep in (0.,.3,1.,2.,3.,5.):
        T,y=ce.setup(ep,N,20); rep(ep,(0*T,0*T,0*T),T,y,'eta=const')
        tt,aa,ok,_=wi.opt(ep,6,80,20); B=wi.cheb(ce.basis(y,ep,6)); rep(ep,np.einsum('k,kjn->jn',aa,B),T,y,'optimized')
import resource; print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20)
