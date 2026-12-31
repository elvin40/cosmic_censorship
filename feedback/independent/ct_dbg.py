from ct import *
N=401;v=np.linspace(0,2.5,N);G=20;li=np.array([8,14,20,20])*G;lj=np.array([14,20,20,20])*G
ph=lambda v:np.exp(-((v-1.3)/.4)**2)-.6*np.exp(-((v-.5)/.3)**2);h=hof(v,ph(v));t=thr(v,h[None])
Kf=lambda h:resp(v,h[None],0*h[None],li,lj)[1]
for s in (.05,.2,.8):
  f=s*t*ph(v);H=s*t*h
  for kc in (-4.,-.01,.01):
    a=abs(kc)**.5;sg=-np.sign(kc);S=np.sinh if kc<0 else np.sin;Cc=np.cosh if kc<0 else np.cos;c=Cc(a*(f-.2));cp=(a*S(a*(f-.2)) if kc<0 else -a*S(a*(f-.2)));w=(cp**2-kc*c*c)/2
    fv=np.gradient(f,v,edge_order=2);y=w*fv;dl=np.r_[0,np.cumsum((y[1:]+y[:-1])*np.diff(v)/2)];e=1e-3/abs(kc);dK=(Kf(H+e*hof(v,dl))-Kf(H-e*hof(v,dl)))/2/e
    print(s,kc,respk(v,H[None],hof(v,c)[None],kc,li,lj)[2][0]/dK, 'DK',dK)
