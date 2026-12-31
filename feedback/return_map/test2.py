"""usage test2.py NAME RES. (1) theta^2-a on C and the shift response Q(t); (2) q_amp(t)=d log(1+a_C)/ds and d gamma/ds at fixed (r,V) over 3 basic times, start phases j/8;
(3) one-direction quotients for control profiles; (4) linearized two-ray identity on -1<sigma<0 for the top mode."""
from modes import *
nm,res=sys.argv[1:3]; s,H,sg,c0,hf=background(nm,res); m={'s1':200,'s2':400,'s3':400,'s51':800}[nm]; x=s.x; nx=s.nx; ts=np.arange(m+1)/m*H; dt=H/m; r3=np.sqrt(3)/6; ep=1e-30
E=[]
for i in range(m): L=s.rhs(hf(ts[i]+np.array([.5-r3,.5+r3])*dt),True)[1]; E.append(expm(dt/2*(L[0]+L[1])+np.sqrt(3)/12*dt*dt*(L[1]@L[0]-L[0]@L[1])))
hs=hf(ts); a,th,ph=cone(s,hs); tr=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])/2*dt)]; kap=np.trapezoid(a,ts)/H
b=tr(1-a); src=np.exp(b)*(1+a)*(th**2-a); I=tr(src); Q0=I[-1]/(np.exp(b[-1])-1); Q=(I+Q0)/np.exp(b)   # e^b Q = int_{-inf}^t e^b a_sigma
q_=th**2-a; print(nm,res,'theta^2-a on C in [%.3f, %.3f]; min|theta| %.1e; shift response of gamma: Q in [%.3f, %.3f]'%(q_.min(),q_.max(),abs(th).min(),Q.min(),Q.max()))
def da(i,d): G=s.fields((hs[i]+1j*ep*d)[None])[1][0]@s.eC; return G.imag/ep,G.real-1
for j in range(0,m,m//8):
    d=hs[j]-hs[j,0]; q=[];g=0.;gm=[];old=None
    for i in range(3*m+1):
        k=(j+i)%m; sgn=sg**((j+i)//m); D_,a_=da(k,sgn*d if sg<0 else d); q.append(D_/(1+a_)); g+=0 if old is None else (old+D_)*dt/2; old=D_; gm.append(g); d=E[k]@d
    q=np.array(q); gm=np.array(gm); n=np.arange(len(q))*dt
    print('  start %.3f: min q_amp %.4f (at t-t0=%.3f), sign changes %d; dgamma/ds: min after the first step %.2e, sign changes %d'%(ts[j]/H,q.min(),n[q.argmin()],(q[1:]*q[:-1]<0).sum(),gm[1:].min(),(gm[2:]*gm[1:-1]<0).sum()),flush=True)
R=lambda d:((d-s.A@d)*np.sqrt(abs(np.gradient(x))))[x<=1]
prof={'h':None,'x^2':x**2,'x^4':x**4,'x':x,'gauss.5':np.exp(-20*(x-.5)**2),'gauss.8':np.exp(-50*(x-.8)**2),'cos(6x)':np.cos(6*x)}; lam=np.load('top_%s_%s.npz'%(nm,res))
print('  one-direction quotient <Pd,d>/<d,d> as rate log|.|/H and sign, phases j/8')
for n,p in prof.items():
    o=[]
    for j in range(0,m,m//8):
        d0=hs[j]-hs[j,0] if p is None else p; d=d0
        for i in range(m): d=E[(j+i)%m]@d
        z=sg*(R(d)@R(d0))/(R(d0)@R(d0)); o.append('%+d:%.2f'%(np.sign(z),np.log(abs(z))/H))
    print('   %-8s'%n,' '.join(o),flush=True)
# (4) linearized identity
T=np.load(D+'/top_%s_%s.npz'%(nm,res)); tt,dm=T['ts'],T['d']; hh=T['h']; top=json.load(open([f for f in __import__('glob').glob(D+'/%s_%s_*.json'%(nm,res))][0]))['modes'][0]['rate']; mm=len(tt)-1
j=(x>.2)&(x<=1+1e-9); z=hh+1j*ep*dm; thz,G,B=s.fields(z); phz=z-thz; ft=lambda f:mis(tt,f,k=7).derivative()(tt); pt=ft(phz.real)+1j*ep*(ft(phz.imag/ep)+top*phz.imag/ep)
W=B[:,j]/x[j]; aa=(G/B)[:,j]-1; t_=thz[:,j]; ze=-(pt[:,j]+(1-W)*t_)/W; y=1+aa; F=2*t_**2+4/y; S=3*(1-aa)**2/y+y*(t_+2*ze/y)**2; me=lambda f:np.trapezoid(f.imag/ep,tt,axis=0)/H; sig=np.log(x[j]); f=lambda v:mis(sig,v,k=5)
lhs=top*f(me(F)).integrate(-1,0)+f(me((1-W)*F+W*(1-aa)))(0.)-f(me((1-W)*F+W*(1-aa)))(-1.); rhs=f(me(W*S)).integrate(-1,0); print('  linearized two-ray identity: lam*int<dF> %.5f + boundary %.5f = %.5f ; int<d(WS)> = %.5f'%(top*f(me(F)).integrate(-1,0),lhs-top*f(me(F)).integrate(-1,0),lhs,rhs))
