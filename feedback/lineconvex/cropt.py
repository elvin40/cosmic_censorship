"""Minimize the response dK(y,v)*v^2/flat to a central mass jump over free data h (constant near the center), all labels y,v>12rho. (1+1) search, final on 3 grids."""
from cr import *;import sys,os
RHO=.01
def basis(b,v):
    cut=v**4/(v**4+.06**4)
    if b=='cos': B=[cut*np.cos(np.pi*k*v) for k in range(1,13)]
    if b=='log': l=np.log(v+1e-9);B=[np.tanh((l-c)/.25) for c in np.linspace(-2.6,-.05,12)]
    if b=='pul': B=[np.exp(-((v-c)/.045)**2) for c in np.linspace(.15,.97,12)]
    if b=='last': l=np.log(1-v+1e-3);B=[cut*np.tanh((l-c)/.4) for c in np.linspace(-6,-.3,12)]
    return np.array(B)
def ev(b,x,f,N):
    v,vp=grid(N,RHO) if b!='last' else gl(N);h=x@basis(b,v);h=h/np.ptp(h);s=thr(v,vp,h,1e-7);h=h*s*f;th=h-np.r_[h[0],cumt(h,vp)[1:]/v[1:]]
    V=v.copy();V[0]=1;g=np.exp(cumt(th*th/V,vp));nu=np.r_[1,cumt(g,vp)[1:]/v[1:]];a=g/nu-1;I=v/(v*v+RHO**2)**1.5*g/nu;q=I+a/V*nu*cumt(I/nu,vp)
    KK,SS,Kc,c=runK(v,vp,np.array([h,th*q]),np.array([0*v,q]),False,True)
    if c!=-1: return 9.,()
    z=KK[:,1]*(v*v+RHO**2)**1.5/V;i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];M=(j>=i+4)&(v[None]>.12);z=np.where(M,z,9.);k=np.unravel_index(np.argmin(z),z.shape)
    return float(z[k]),(round(float(v[2*k[0]]),4),round(float(v[k[1]]),4),round(float(KK[k[0],0,k[1]]),4),round(float(Kc[0,:-1].max()),2))
def gl(N):  # cluster at both ends
    t=np.linspace(0,1,N);F=lambda v:.4*np.arcsinh(v/RHO)/np.arcsinh(1/RHO)+.2*v+.4*(1-np.arcsinh((1-v)/1e-3)/np.arcsinh(1e3));lo=np.zeros(N);hi=np.ones(N)
    for _ in range(100): m=(lo+hi)/2;k=F(m)<t;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    v=hi;v[0]=0;v[-1]=1;return v,1/(.4/np.arcsinh(1/RHO)/np.hypot(v,RHO)+.2+.4/np.arcsinh(1e3)/np.hypot(1-v,1e-3))/(N-1)
if __name__=='__main__':
    F='cropt.jsonl'
    for sd in range(int(sys.argv[1]),int(sys.argv[2])):
        for b in ('cos','log','pul','last'):
            f=(.4,.9,.99)[sd%3];g=np.random.default_rng(sd);x=g.normal(size=12);y=ev(b,x,f,161)[0];st=.4
            for it in range(250):
                z=x+st*g.normal(size=12)*(g.random(12)<.5);u=ev(b,z,f,161)[0]
                if u<y: x,y=z,u;st*=1.4
                else: st*=.93
                if st<.01: st=.3
            fin=[ev(b,x,f,N) for N in (161,321,641)];open(F,'a').write(json.dumps([b,f,sd,fin,list(x)])+'\n');print(b,f,sd,fin,flush=True)
