"""First cone: w_y(0,v)=mean_t(e^{sg L_v}-e^{sg L_t})/v against both codes at small y; and D^2 log w>0 there at strength 0.3..0.99 of threshold. Dust: Taylor coefficients of w=sg*A/(R-S), S_v=w, are >=0."""
from ladv import *
for b,sd in (('cos',1),('last',2),('step',4)):
    N=1201;v,vp=grid(b,N);x=np.random.default_rng(sd).normal(size=13);h=prof(b,x,v);h=(h-h[0])/np.ptp(h);s=thr(v,vp,h)
    for f in (.3,.9,.99):
        H=np.array([s*f*h,s*f*h,0*v]);KK,_,_,_=runK(v,vp,H,np.zeros((3,N)),False,True);w,w1,w2=jets(KK);th=H[0]-np.r_[H[0,0],cumt(H[0],vp)[1:]/v[1:]];L=cumt(th**2/np.r_[1,v[1:]],vp)
        m=lambda g:cumt(g,vp)[1:]/v[1:];B0=((np.exp(L)[1:]-m(np.exp(L)))/v[1:])
        for j in (N//2,N-3):
            print(b,f,'v=%.2f'%v[j],'L=%.2f'%L[j],'w/y at 3 cones',[round(float(w[i,j]/v[2*i]),5) for i in (2,4,8)],'limit %.5f'%B0[j-1],'D^2 log w',[round(float(((w2[i,j]+w1[i,j])*w[i,j]-w1[i,j]**2)/w[i,j]**2),4) for i in (2,4,8)])
