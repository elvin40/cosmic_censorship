"""Motion of the first singular ray v_*(s) for s above threshold: exponent in s-s*. Compared with gamma and gamma(1-<a>)."""
from s4 import *
G=lambda r,c,w:r*np.exp(-((r-c)/w)**2)
for n,R,f in (('pulse',4.5,lambda v:v*np.exp(-((v-1.2)/.35)**2)),('pair',5.2,lambda v:np.exp(-((v-1)/.3)**2)-.55*np.exp(-((v-2.2)/.5)**2))):
    c=None
    for it,e in ((0,0),(1,1e-1),(2,1e-2),(3,1e-3),(4,1e-4)):
        v,vp=lin(R,1201) if c is None else sinhgrid(R,2401,c,e,.75);s0=thr(v,vp,f(v),1e-14);K=run(v,vp,s0*(1-1e-12)*f(v)[None],False,False)[2][0];c=v[np.nanargmax(K[:-3])]
        print(n,len(v),'threshold %.10f critical ray %.6f Kmax %.2f'%(s0,c,np.nanmax(K[:-3])),flush=True)
    E=10.**-np.arange(1,10.01,.25);X=[]
    for e in E:
        h=s0*(1+e)*f(v);lo,hi=20,len(v)-1
        while hi-lo>1:
            m=(lo+hi)//2
            if ok(v[:m+1],vp[:m+1],h[:m+1]): lo=m
            else: hi=m
        X.append(c-v[lo])
    X=np.array(X);print('  eps, c-v_*:',' '.join('%.0e:%.3e'%q for q in zip(E[::2],X[::2])))
    for a,b in ((1e-9,1e-2),(1e-8,1e-3),(1e-9,1e-4)):
        m=(E<=b*1.01)&(E>=a*.99)&(X>0);L=np.log(E[m]);A=lambda om:np.c_[L,np.ones(m.sum()),np.cos(om*L),np.sin(om*L),np.cos(2*om*L),np.sin(2*om*L)]
        om=2*np.pi/np.log(100.153);p=np.linalg.lstsq(A(om),np.log(X[m]),rcond=None)[0];print('  fit eps %.0e..%.0e: exponent %.4f (plain %.4f). gamma=0.374; gamma(1-<a>)=0.2296'%(a,b,p[0],np.polyfit(L,np.log(X[m]),1)[0]),flush=True)
