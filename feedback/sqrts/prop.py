"""Pointwise propagation tests. With x=S_y or x=S_v (jets x0,x1,x2), sqrt S convex would follow by integration if  A(x)=2 x2 S0 - x1 S1 + x0 S1^2/(2 S0) >= 0 at all labels.
Prints min of A/(S0*scale) and fraction of labels with A<0. scale=max over labels of |2 x2 S0| /S0. Data: random cosines, 0.5 and 0.95 of threshold; and the class of ATOMS 3.2."""
import sys;sys.path.insert(0,'../review_four');from s4 import *
def A(x,S): return 2*x[2]*S[0]-x[1]*S[1]+x[0]*S[1]**2/(2*S[0])
def lam(K): e=np.exp(-K[0]);return np.array([1-e,e*K[1],e*(K[2]-K[1]**2/2)])
for sd in range(4):
    for f in (.5,.95):
        o=[]
        for N in (201,401):
            v,vp=lin(1.,N);g=np.random.default_rng(sd);c=g.normal(size=(2,8));B=np.array([np.cos(np.pi*k*v) for k in range(1,9)]);h,d=c@B;h=h-h[0];d=d-d[0];s=thr(v,vp,h,1e-6)*f;KK,SS,_,_=run(v,vp,ser(s*h,s*d,0*h));y=v[::2];n=len(y)
            q=[]
            for nm in 'yv':
                m=[];sc=[]
                for a in range(2,n-1):
                    j=np.arange(2*a+8,N);S=SS[a][:,j];x=(SS[a+1][:,j]-SS[a-1][:,j])/(y[a+1]-y[a-1]) if nm=='y' else lam(KK[a][:,j]);m+=list(A(x,S)/S[0]);sc+=list(abs(2*x[2]))
                m=np.array(m);q.append((nm,round(float(m.min()/max(sc)),4),round(float((m<0).mean()),3)))
            o.append(q)
        print('cos',sd,f,o,flush=True)
v,vp=sinhgrid(1.3,801,0.,1e-9,.8)
import numpy as np
r=v+0.;L=lambda a:np.log((r*r+1e-16)/(r*r+2.5e-5))*.5+r*r*(1/(r*r+1e-16)-1/(r*r+2.5e-5))
z=np.exp(-((v-1)/.05)**2);F=lambda x,zz:x*L(0)+zz*z
h=F(.36,.70);d=F(.3816-.3384,.56-.84)/2;h=h-h[0];d=d-d[0]
KK,SS,_,c=run(v,vp,ser(h,d,0*h));y=v[::2]
for y0 in (1e-9,1e-8,1e-7,1e-6,1e-4,1e-2):
    a=np.argmin(abs(y-y0));S=SS[a][:,-1];w=lam(KK[a][:,-1]);print('class 3.2: y %.1e'%y[a],'v=V: A for S_v rel. %.4f'%(A(w,S)/(abs(2*w[2])*S[0])),'w2/w0 %.4f'%(w[2]/w[0]),'G of sqrt S',1-S[1]**2/(4*S[0]*S[2]),'G of sqrt(1-lam)',1-w[1]**2/(4*w[0]*w[2]))
