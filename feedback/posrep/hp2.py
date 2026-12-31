"""High-order Hankel test at fixed target labels, compared between two resolutions. hp2.py name n p1 f1 p2 f2 (f = panel refinement factor)."""
from spec import *;import json,time
setp(200);e=gmpy2.exp;m=mpfr;nm,n=sys.argv[1],int(sys.argv[2]);RS=[(int(sys.argv[i]),int(sys.argv[i+1])) for i in range(3,len(sys.argv),2)]
if nm[:4]=='step':
    x=json.load(open('stepx.json'))[nm[4:]];cs=np.linspace(-6,-.2,13);h=lambda v:sum(m(float(a))*v**4/(v**4+e(4*m(float(c)))) for a,c in zip(x,cs));base=[0.]+[float(np.exp(-7.2+7.2*i/9)) for i in range(10)]
    T=[(y,v) for y in (.0003,.001,.003,.01,.05,.2,.5,.8) for v in (.002,.01,.03,.1,.3,.6,.8,.9,1.) if v>1.15*y]+[(v,v) for v in (.01,.05,.2,.5,.8,1.)]
elif nm=='thin':
    h=lambda v:e(-((v-m('0.99'))/m('0.004'))**2);base=[0.,.6,.85,.93,.965,.976,.982,.987,.992,.996,1.]
    T=[(y,v) for y in (.05,.3,.6,.8,.9,.95,.97,.98,.985) for v in (.982,.986,.988,.99,.993,.996,1.) if v>y+.0015]+[(v,v) for v in (.985,.988,.99,.993,.996,1.)]
elif nm=='pulse':
    h=lambda v:e(-((v-m('0.4'))/m('0.1'))**2);base=[0.,.15,.25,.33,.4,.47,.55,.65,.8,1.]
    T=[(y,v) for y in (.03,.1,.15,.2,.25,.3,.35,.4,.5,.6,.8) for v in (.25,.3,.35,.4,.45,.5,.6,.8,1.) if v>1.05*y]+[(v,v) for v in (.3,.4,.5,.6,.8,1.)]
elif nm=='sin12': h=lambda v:gmpy2.sin(12*v);base=[0.,.2,.4,.6,.8,1.];T=[(y,v) for y in (.01,.05,.2,.4,.6,.8) for v in (.1,.3,.5,.7,.9,1.) if v>1.1*y]+[(v,v) for v in (.2,.5,.8,1.)]
T.sort();res=[]
for p,f in RS:
    t=time.time();b=np.interp(np.arange((len(base)-1)*f+1)/f,np.arange(len(base)),base);br=[m(float(z)) for z in b];s=S(br,p);c,a=series(s,[h(v) for v in s.v],n);o=[]
    for (y,v) in T:
        j=min(int(np.searchsorted(b,v,'left'))-1,len(b)-2);lv=lag(s.xv,s.bv,(m(v)-s.c[j])/s.h[j]);J=slice(j*(p+1),(j+1)*(p+1))
        if y==v: o.append([lv.dot(q[J]) for q in a]);continue
        i=min(int(np.searchsorted(b,y,'left'))-1,len(b)-2);ly=lag(s.xy,s.by,(m(y)-s.c[i])/s.h[i]);o.append([ly.dot(q[i*p:i*p+p,J].dot(lv)) for q in c])
    res.append(o);print(nm,'p',p,'panels',len(b)-1,'%.0fs'%(time.time()-t),flush=True)
A,B=res[-2:];conv=0;neg=[];unc=[];mn={};arr={}
for (y,v),qa,qb in zip(T,A,B):
    err=max(abs(float(u/w-1)) for u,w in zip(qa,qb));ha,hb=hank(qa),hank(qb);ok=err<1e-2 and all(len(x)==len(z) and all(abs(p1/p2-1)<.1 for p1,p2 in zip(x,z)) for x,z in zip(ha,hb))
    if not ok:
        # largest order that is converged
        k=0
        while k<n and abs(float(qa[k]/qb[k]-1))<1e-2: k+=1
        unc.append((y,v,k))
    else:
        conv+=1
        if any(q<=0 for q in qb) or any(min(z)<=0 for z in hb): neg.append((y,v,[['%.2e'%q for q in z] for z in hb]))
        for sh in (0,1):
            for d,q in enumerate(hb[sh]):
                D_=arr if y==v else mn
                if d and ((sh,d+1) not in D_ or q<D_[sh,d+1][0]): D_[sh,d+1]=(q,y,v)
print(nm,'orders',n,'labels',len(T),'converged',conv,'| violations among converged:',len(neg),neg[:2]);print('  min pivots interior',{k:('%.3e'%z[0],z[1],z[2]) for k,z in sorted(mn.items())});print('  min pivots arrival',{k:('%.3e'%z[0],z[2]) for k,z in sorted(arr.items())});print('  not converged (y,v,orders ok):',unc[:14],len(unc))
r=[(float(q[0]*q[2]/q[1]**2),float(q[0]**2*q[3]/q[1]**3),t) for q,t in zip(B,T)];print('  min c1c3/c2^2 %.5f at %s; min c1^2c4/c2^3 %.5f'%(min(r)[0],min(r)[2],min(z[1] for z in r)),flush=True)
