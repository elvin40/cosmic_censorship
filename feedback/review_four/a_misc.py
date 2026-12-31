"""(A4) a^3 b coefficient on ramps, (A5) motion of the first singular ray above threshold, (A6) h=qv, constant check, ray formula"""
from a_flow import *
# A4: H_k = ramp of length 1/8 starting at (k-1)/8 .. ; the author's step 2 and 7 -> try both index conventions
def step(x,k,w=1/8): return np.clip((x-k*w)/w,0,1)
for c in ((2,7),(1,6)):
    for N in (161,321,641,1281):
        x,vp=lin(1.,N);a,b=step(x,c[0]),step(x,c[1]);h=.1
        # coefficient of a^3 b in K: d/db at b=0 of K(a H + b H'), odd part cubic in a: series in t of K1 along a
        z=[];q=np.array([.2,.3,.4,.5])
        for A in q: z.append(run(x,vp,ser(A*a,b),False,False)[2][1,-1])
        c3=np.linalg.solve(np.array([[A,A**3,A**5,A**7] for A in q]),z);print('A4 steps',c,N,'coef ab %.5e a^3b %.5e'%(c3[0],c3[1]),'W: a^3b %.5e'%0)
# A5
f=lambda v:v*np.exp(-((v-1.2)/.35)**2)
import json
N=801;v,vp=lin(3.,N);s0=thr(v,vp,f(v),1e-13);K=run(v,vp,s0*f(v)[None],False,False)[2][0];c=v[np.argmax(K)]
for eps in (1e-3,1e-5):
    pass
v,vp=sinhgrid(3.,2001,c,1e-4,.8);s0=thr(v,vp,f(v),1e-15);K=run(v,vp,s0*f(v)[None],False,False)[2][0];c=v[np.argmax(K)]
print('A5 threshold',s0,'critical ray',c);E=10.**-np.arange(1,8.01,.25);X=[]
for e in E:
    # first singular ray: smallest V such that ray V does not arrive. truncate the domain
    s=s0*(1+e);lo,hi=0,len(v)-1
    lo=20
    while hi-lo>1:
        m=(lo+hi)//2
        if ok(v[:m+1],vp[:m+1],s*f(v[:m+1])): lo=m
        else: hi=m
    X.append((c-v[lo]))
X=np.array(X)
for e,q in zip(E,X): print('   eps %.2e  V-v_*(s) %.4e'%(e,q))
m=(E<2e-2)&(E>5e-8);L=np.log(E[m]);om=2*np.pi*.37385/1.72273
A=np.c_[L,np.ones(m.sum()),np.cos(om*L),np.sin(om*L)];p=np.linalg.lstsq(A,np.log(X[m]),rcond=None)[0];print('A5 exponent (with periodic term) %.4f; plain %.4f; gamma=.374, gamma*(1-.386)=%.4f'%(p[0],np.polyfit(L,np.log(X[m]),1)[0],.374*.614))
x,vp=lin(1.,801);print('A6 threshold of h=q v:',thr(x,vp,x))
