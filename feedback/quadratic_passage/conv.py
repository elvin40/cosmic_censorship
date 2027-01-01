"""The passage in X=x/rho_c between the same times tau_e, tau_x for all solutions: convergence of the operator P_n, of the data that arrive (v_n: image of h_x at tau_x under the rest of the half period), of the background.
Norms: weight w=X^2/(1+X^2)^2 at entry and exit without the factor (1-x). Reference: solution 6. usage: conv.py tau_e tau_x A"""
from quad import *
te,tx,A=map(float,sys.argv[1:4]); q=(2.,-2.,1.); NM=os.environ.get('NM','2 3 4 5 5A 6 7').split(); O={}; Xg=np.sinh(np.linspace(0,np.arcsinh(300.),500))
def step(b,t0,t1,dt0):
    n=max(1,int(round((t1-t0)/dt0))); dt=(t1-t0)/n; P=np.eye(b.N)
    for i in range(n): t=t0+(i+.5)*dt; A1,A2=(b.Lp(b.f((t+c*dt)/b.H)) for c in (-g3,g3)); P=expm(dt/2*(A1+A2)+np.sqrt(3)/12*dt**2*(A2@A1-A1@A2))@P
    return P
mb=36; tk=np.r_[[0]*3,np.linspace(0,1,mb-2),[1]*3]; bas=lambda X:np.nan_to_num(BSpline(tk,np.eye(mb),3)(np.minimum(np.arcsinh(X)/np.arcsinh(A),1-1e-13))*(X<A)[:,None])[:,:-3]      # C^2 functions with support in X<A
for nm in NM:
    r=Run(nm,48); b=r.b; t0=r.tf+te; P=step(b,t0,r.tf+tx,b.dt); fe,fx=b.f(t0/b.H),b.f((r.tf+tx)/b.H); L=step(b,r.tf+tx-b.H,t0,b.dt); v=L@b.f((r.tf+tx-b.H)/b.H)['hx']; Xe,Xx=b.x/fe['rc'],b.x/fx['rc']; it=lambda X,Y:np.stack([np.interp(Xg,X,c,right=np.nan) for c in np.atleast_2d(Y.T)],1)
    D_=b.o.D; O[nm]=dict(Pb=b.o.ev(np.minimum(Xg*fx['rc'],1.))@(P@bas(Xe)),Pv=b.o.ev(np.minimum(Xg*fx['rc'],1.))@(P@v),v=b.o.ev(np.minimum(Xg*fe['rc'],1.))@v,Re=1/fe['rc'],Rx=1/fx['rc'],the=b.o.ev(np.minimum(Xg*fe['rc'],1.))@fe['th'],thx=b.o.ev(np.minimum(Xg*fx['rc'],1.))@fx['th'],Bx=b.o.ev(np.minimum(Xg*fx['rc'],1.))@fx['B']/fx['rc'],Be=b.o.ev(np.minimum(Xg*fe['rc'],1.))@fe['B']/fe['rc'],ratio=fx['rc']/fe['rc'],Vx=b.o.ev(np.minimum(Xg*fx['rc'],1.))@fx['Vx'],hx=b.o.ev(np.minimum(Xg*fx['rc'],1.))@fx['hx'],Ve=b.o.ev(np.minimum(Xg*fe['rc'],1.))@fe['Vx'],he=b.o.ev(np.minimum(Xg*fe['rc'],1.))@fe['hx'],sg=np.sign(fx['th'][5]))
    # far part: norm of P on data supported in X>A
    Fe,Fx=Fr(r,0,q,0.,f=fe),Fr(r,0,q,0.,f=fx); Bs=splines(b,90,2*fe['rc'])*1.; g=np.clip((Xe-A)/(.5*A),0,1); g=g*g*(3-2*g); Z=Fe.r[:,None]*(g[:,None]*Bs); U,s,Vt=np.linalg.svd(Z,full_matrices=False); k=s>1e-6*s[0]; T=(g[:,None]*Bs)@(Vt[k].T/s[k]); O[nm]['far']=np.linalg.norm(Fx.pr(Fx.r[:,None]*(P@T)),2) if k.any() and 1/fe['rc']>1.7*A else np.nan
wg=lambda X:np.r_[0,X[1:]**2/(1+X[1:]**2)**2]*np.gradient(X); W=np.sqrt(wg(Xg)); M=A/2.; m=Xg<M
R=O['6']
def pr(Y,V,w):
    e=np.nan_to_num(V)*w; e=e/np.linalg.norm(e); Z=Y*w[:,None]; return Z-np.outer(e,e@Z)
Zi=pr(bas(Xg),R['Ve'],W); _,sv,Vt=np.linalg.svd(Zi,full_matrices=False); kk=sv>1e-4*sv[0]; Gi=Vt[kk].T/sv[kk]      # orthonormal data modulo V_x (metric of solution 6)
mo=lambda o,a:pr(o[a],o['Vx'],W*(Xg<30))@Gi; nr=np.linalg.norm(mo(R,'Pb'),2)
print('tau_e %.2f tau_x %.2f, data in X<%g, output compared in X<30, both modulo V_x; norm of P_6 on these data %.2f'%(te,tx,A,nr))
def cs(a,c,w,V1=None):
    a,c=a*w,c*w
    if V1 is not None: e=V1*w/np.linalg.norm(V1*w); a=a-(a@e)*e; c=c-(c@e)*e
    return (a@c)**2/(a@a)/(c@c)
for nm in NM:
    o=O[nm]; s=o['sg']*R['sg']; Y,Y6=mo(o,'Pb'),mo(R,'Pb'); Y=Y*np.sign((Y*Y6).sum()); d=np.linalg.norm(Y-Y6,2)/nr; c=(Y*Y6).sum()/(Y6*Y6).sum(); dc=np.linalg.norm(Y/c-Y6,2)/nr; w8=W*(Xg<A)
    print('%-3s 1/rho_c entry %6.1f exit %6.1f, log ratio of rho_c %+.3f | |P_n-P_6|/|P_6| %.4f, after a scalar factor (e^%+.2f) %.4f | background: theta entry %.4f exit %.4f, B/rho_c rel. entry %.4f exit %.4f | 1-cos2(v_n,v_6) on X<%g %.4f | cos2(h_x,P v_n) modulo V at exit %.4f | norm of P on X>%g: %.2f'%(nm,o['Re'],o['Rx'],np.log(o['ratio']),d,np.log(abs(c)),dc,abs(s*o['the']-R['the'])[m].max(),abs(s*o['thx']-R['thx'])[m].max(),abs(o['Be']/R['Be']-1)[m].max(),abs(o['Bx']/R['Bx']-1)[m].max(),A,1-cs(o['v'],R['v'],w8),cs(o['hx'],o['Pv'],W*(Xg<min(30,o['Rx'])),o['Vx']),A,o['far']),flush=True)
