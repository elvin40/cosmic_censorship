"""Check D^2K = int Q ds (Theorem 1): the first variation at fixed (s,x) is read off a jet run; D^2X, D^2k by central differences."""
from a_flow import *
G=lambda x,c,w:np.exp(-((x-c)/w)**2)
for n,f,d in (('pulse',lambda x:x*G(x,.4,.12),lambda x:np.cos(5*x)),('pair',lambda x:G(x,.33,.1)-.7*G(x,.67,.08),lambda x:np.sin(9*x)),('v',lambda x:x,lambda x:np.cos(5*x))):
    for s in (.5,.9):
        for N in (401,801):
            x,vp=lin(1.,N);t0=thr(x,vp,f(x));h=s*t0*f(x);KK,HH,Kc,_=run(x,vp,ser(h,d(x),0*x),False,True,True);V=[]
            for y in np.r_[np.linspace(0,.87,30),.9,.92,.94,.96]:
                i=int(round(y*(N-1)/2));j=np.arange(2*i,N);lam=np.exp(-KK[i,0,j]);r=cs(lam,x[j]);r1=cs(-KK[i,1,j]*lam,x[j]);xx=r/r[-1];x1=r1/r[-1]-r*r1[-1]/r[-1]**2;s1=-r1[-1]/r[-1]
                X=np.linspace(0,1,401);h0=CS(xx,HH[i,0,j]);q=h0(X);Xq=Zf(X,q)[3];dl=CS(xx,HH[i,1,j])(X)-h0(X,1)*CS(xx,x1)(X)-Xq*s1
                e=1e-3/max(1,abs(dl).max());P,M=Zf(X,q+e*dl),Zf(X,q-e*dl);Q0=Zf(X,q);D2X=(P[3]+M[3]-2*Q0[3])/e/e;D2k=(P[4]+M[4]-2*Q0[4])/e/e;V.append((-np.log(r[-1]),D2k+dK(q,D2X,401)))
            V=np.array(V);print(n,s,N,'int Q ds %.5f + tail %.1e | D2K %.5f | min Q %.4g max Q %.4g'%(CS(V[:,0],V[:,1]).integrate(0,V[-1,0]),V[-1,1]/2,2*Kc[2,-1],V[:,1].min(),V[:,1].max()),flush=True)
