"""verify mild counterexamples from toy2.npy with an adaptive ODE solver"""
import numpy as np; from scipy.integrate import solve_ivp
src=open('toy2.py').read(); exec(src[:src.index('best=[]')])
o=np.load('toy2.npy'); o=o[(o[:,1]==1)&(o[:,0]<-.3)&(o[:,0]>-4)]; print('candidates F0>0',len(o)); n=0
for r in o[np.argsort(abs(o[:,5])+abs(o[:,6])+.1*abs(np.log(o[:,9])))]:
    _,_,_,_,a1,a3,b3,Y,th,g0,g1,p=r
    c=lambda k,t,d:k**d*np.cos(k*t+d*np.pi/2); s=lambda k,t,d:k**d*np.sin(k*t+d*np.pi/2)
    h=lambda t,d=0:np.array([c(1,t,d)+a3*c(3,t,d),a1*s(1,t,d)+b3*s(3,t,d)]); y=Y*np.array([np.cos(th),np.sin(th)]); g=lambda t:g0+g1*np.cos(2*t+p)
    T=np.linspace(0,np.pi,400); q=[LL(h,y,g,t,1.) for t in T]; bb=max(x[1] for x in q); F=min(x[2] for x in q)
    if bb>-.05 or F<=0: continue
    print('a1 a3 b3 Y th g0 g1 p =',np.round(r[4:],4).tolist(),'| max_t b(h\',h\')=%.3f, min eig F0 = %.3f, max|L_1| %.1f'%(bb,F,max(abs(x[0]).max() for x in q)))
    res=max(abs(q[i][0]@h(T[i],1)-h(T[i],2)).max() for i in range(400)); r0=max(abs(LL(h,y,g,t,0.)[0]@h(t)-h(t,1)).max() for t in T[::20])
    law=0
    for t in T[::20]:
        for e in (0,.5,1): L=LL(h,y,g,t,e)[0]; law=max(law,abs(L.T@J+J@L-2*J+np.outer(y,y@L)-np.outer(y@L,y)).max())
    print('   defects: L0h-h\' %.1e, L1h\'-h\'\' %.1e, law %.1e'%(r0,res,law))
    for e in (0,.1,.25,.5,.75,.9,1.):
        M=np.array([solve_ivp(lambda t,u:LL(h,y,g,t,e)[0]@u,(0,np.pi),v,rtol=1e-10,atol=1e-12,method='LSODA').y[:,-1] for v in np.eye(2)]).T; w=np.linalg.eigvals(M); print('   eps %.2f multipliers'%e,np.round(w,5),'rates',np.round(np.log(abs(w))/np.pi,4))
    n+=1
    if n==3: break
