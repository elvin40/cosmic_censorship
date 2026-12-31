from ref import *;from prof import P;from upper import S0,etac,run;from major import major,cells
from ctrl import solve
# (a) majorant against evolution at s_minus (N=400 cells) ; (b) Theorem 1: X=P^2 r1^2 nonincreasing for q=2
for n,sm in dict(linear=1.8338,pulse=.4684,pair=.4614,packet=.269,step=.8117).items():
    R,h,hp=P[n];ok,K,H=major(sm*cells(n,hp,R,400),R/400);v,vp=lin(R,1601);A,E,C,T,l,_=go(v,vp,sm*h(v),store=1);k=Klog(E,vp[::2])[0]
    j=np.minimum((v[::2]/R*400).astype(int),399);print(n,'supersolution',ok,'max K true %.4f, majorant %.4f; true<=majorant:'%(k.max(),K.max()),bool(np.all(k[1:]<=K[j][1:]+1e-9)))
rng=np.random.default_rng(1);w=0
for t in range(30):
    v,vp=lin(1.,601);a=rng.normal(size=12);d=np.interp(v,np.linspace(0,1,12),np.sign(a) if t%2 else a);d*=2/abs(d).max();hh=np.r_[0,np.cumsum((d[1:]+d[:-1])/2*np.diff(v))]
    A,E,C,T,l,_=go(v,vp,hh,store=2)
    # h on cone = (r phi)_x/r_x ; use X through r, m: slope from m is noisy, so rebuild h by h_y=K_y theta is skipped: use P via finite differences of h from phi
    # th^2 = 2 dm/dr /(1-2m/r): |theta|<=P r/2 and theta/r at the center = p/2 -> check sup (2|theta|/r)*r1 <= 2
    x=[]
    for k_ in range(0,280,4):
        i=2*k_;r=A[k_,1,0,i:];m=A[k_,3,0,i:];N_=1-2*m[1:]/r[1:];th2=np.maximum(np.gradient(2*m,r)[1:]/N_,0);g=slice(20,-3);x.append((2*np.sqrt(th2)/r[1:])[g].max()*r[-1])
    w=max(w,max(x))
print('Theorem 1, 30 random slopes with q=2: largest 2|theta| r1/r over cones =',w,'(bound 2)')
# (c) (T) on regular runs
for n in P:
    R,h,hp=P[n];b=0
    for f in (.9,.99,.9999):
        v,vp=lin(R,1201);A,E,C,T,last,nn=go(v,vp,S0[n]*f*h(v),store=2)
        for i in range(0,last-60,8):
            k=i//2;st=6;r=A[k,1,0,i+st::st];m=A[k,3,0,i+st::st];t=r[:,None]/r[None,:]
            with np.errstate(all='ignore'): b=max(b,np.nanmax(np.where((t<1)&(t>1/np.e),2*(m[None,:]-m[:,None])/r[None,:]/etac(t),0)))
    print(n,'largest ratio of (T) on regular runs %.3f'%b)
# (d) optimal control value of the same estimate
ps=(1.1,1.2,1.35,1.5,2.,3.);Gs={p:solve(p,6.,161,81,.04,5.,8.,6.,50)[0] for p in ps};sg=np.arange(len(Gs[1.1]))*.04
for Q in (1,2,3.3,6,10,20):
    vv=(np.arange(20)+.5)/20;b=min((p*c+np.interp(np.log((Q+vv)/c),sg,Gs[p]).mean(),p,c) for p in ps for c in np.geomspace(.05,Q,60));t=Q/(1+Q)
    print('r1/d',Q,'(T): %.3f'%((1+Q)*etac(t)),'control value %.3f p=%.2f c=%.2f'%b,flush=True)
# (e) amplitude at which (T) with half of its constant would hold on the initial cone
import upper
for n in P:
    o=S0[n];S0[n]=o*.8;q=run(n,8.,1.02,False);S0[n]=o;k=np.flatnonzero(q[:,1]>=.5);print(n,'(T)/2 first holds at s/s* =',round(q[k[0],0]*.8,2) if len(k) else None)
