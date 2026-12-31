"""where is the residual of the evolved field? local derivative in t; several degrees of the fit in x"""
from newton import *
z=np.load('field_3000.npz'); x=z['x'];I=x<=1.0001
for k,(A,B) in (('2',(7,12.5)),('3',(10.6,14.5))):
    T=z['T'+k];t=z['t'+k];m=(T>A)&(T<B); Y=z['Y'+k][m][:,I]; t=t[m]
    for deg,tdeg in ((16,30),(24,40),(30,40)):
        c=C.chebfit(2*x[I]-1,Y.T,deg).T; tau=2*(t-t[0])/(t[-1]-t[0])-1; ct=C.chebfit(tau,c,tdeg); tq=np.linspace(-.85,.85,80); co=C.chebval(tq,ct).T; cd=C.chebval(tq,C.chebder(ct)).T*2/(t[-1]-t[0]); o=dss.X(40); H=C.chebval(2*o.x-1,co.T); Ht=C.chebval(2*o.x-1,cd.T); R=Ht-dss.rhs(o,H)
        r=np.sqrt(np.mean(R**2,0)); j=[np.argmin(abs(o.x-q)) for q in (0,.02,.05,.1,.2,.4,.6,.8,.95,1)]; print('stage',k,'deg',deg,tdeg,'rms h_t %.2f'%np.sqrt(np.mean(Ht**2)),'residual rms at x=0,.02,.05,.1,.2,.4,.6,.8,.95,1:',np.round(r[j],4),'fit rms %.1e'%np.sqrt(np.mean((C.chebval(2*x[I]-1,c.T)-Y)**2)))
