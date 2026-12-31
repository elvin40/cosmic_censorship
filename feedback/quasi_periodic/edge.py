"""Forward evolution inside the threshold between dispersal and collapse, for a time longer than one bisection in double precision permits.
Label-frame flow h_t=(B-y)h_y+(G-B)theta/y on y=r/r_out in [0,1]; y=1 is an ingoing ray a little outside the past cone C, t=-log r_out. Finite differences (6 points) on y=eps*sinh(s), RK4.
Stage: one-parameter family x(1+p); 24 values of p per pass; collapse = max a > 6, dispersal = max a < 0.03. After the bracket reaches rounding level: take the common state at the time when both ends of the bracket differ by 1e-5,
find C there by tracing the rays that arrive near the center at the end, cut the domain at pad*r_C, interpolate, and start the next stage. Output: extrema of the central field phi_c, its swings, and the times -log(u*-u) of the extrema.
The swing of phi_c does not depend on any choice of frame: 3.66 and 5.68 for (2,1), see refs.py for the other solutions.
usage: edge.py start tag stages   start: mode:<state>:<phase>:<c2,c3,..>:<size>  or  rand:<seed>.   data/edge_<tag>.npz, resumes after each stage"""
import os,sys; sys.dont_write_bytecode=True; os.environ.setdefault('OMP_NUM_THREADS','2'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','2')
import numpy as np; from scipy.interpolate import make_interp_spline as mis; D0=os.path.dirname(os.path.abspath(__file__)); F0=D0+'/..'
M=int(os.environ.get('M',170)); eps=float(os.environ.get('EPS',.04)); dt=float(os.environ.get('DT',.0012)); PAD=float(os.environ.get('PAD',1.1)); NB=24; YMIN=float(os.environ.get('YMIN',.02)); YE=float(os.environ.get('YE',2.5)); BACK=float(os.environ.get('BACK',12))
s=np.linspace(0,np.arcsinh(1/eps),M); ds=s[1]; y=eps*np.sinh(s); y[-1]=1; yi=np.r_[0,1/y[1:]]; jac=eps*np.cosh(s)
def wts(off,order): P=np.vander(off,increasing=True).T; k=np.arange(len(off)); return np.linalg.solve(P,(k==1).astype(float) if order==1 else 1/(k+1.))
Dy=np.zeros((M,M)); I=np.zeros((M,M))
for i in range(M): a=min(max(i-2,0),M-6); j=np.arange(a,a+6); Dy[i,j]=wts(j-float(i),1)/ds/jac[i]
for i in range(M-1): a=min(max(i-2,0),M-6); j=np.arange(a,a+6); I[i+1]=I[i]; I[i+1,j]+=wts(j-float(i),-1)*ds*jac[j]
A=I*yi[:,None]; A[0,0]=1; Y,YI=y[:,None],yi[:,None]
def F(x):
    th=x-A@x; g=np.exp(I@(th*th*YI)); B=A@g; gC=B[-1:]; a=g/B-1; B=B/gC; return (B-Y)*(Dy@x)+(g/gC-B)*th*YI,a,B,gC
def rk(x):
    k1,a,B,gC=F(x); k2=F(x+dt/2*k1)[0]; k3=F(x+dt/2*k2)[0]; k4=F(x+dt*k3)[0]; return x+dt/6*(k1+2*k2+2*k3+k4),a,B,gC
def classify(X,tmax):
    """outcome +1 collapse, -1 dispersal, 0 undecided; decided columns are frozen"""
    n=X.shape[1]; out=np.zeros(n,int); tm=np.full(n,tmax); act=np.arange(n); X=X.copy()
    for i in range(int(tmax/dt)):
        with np.errstate(all='ignore'): X,a,_,_=rk(X)
        if i%10==0:
            m=a.max(0); c=np.where((m>6)|~np.isfinite(m),1,np.where(m<.03,-1,0)); d=c!=0
            if d.any(): out[act[d]]=c[d]; tm[act[d]]=i*dt; X=X[:,~d]; act=act[~d]
            if len(act)==0: break
    return out,tm
def record(x,tmax,sep=None):
    """trajectory of the two bracket ends (columns of x); stops when they differ by sep"""
    H=[]; 
    for i in range(int(tmax/dt)):
        x2,a,B,gC=rk(x); d=abs((x[:,0]-x[0,0])-(x[:,1]-x[0,1])).max()
        if i%5==0: H.append((i*dt,x.copy(),d,a.max(0),B[:,0].copy(),gC[0,0]))
        if d>sep or not np.isfinite(d): break
        x=x2
    return H
def core(x):
    g=np.exp(I@((x-A@x)**2*yi)); L=I@((g/(A@g)-1)*yi); return np.interp(.7,L,y) if L[-1]>.7 else 1.                    # radius with int a dy/y = 0.7
def traj(x,br):
    H=record(np.stack([x*(1+br[0]),x*(1+br[1])],1),30.,.02); t=np.array([h[0] for h in H]); X=np.array([h[1][:,0] for h in H]); B=np.array([h[4] for h in H]); gC=np.array([h[5] for h in H]); rout=np.exp(-t)
    uu=np.r_[0,np.cumsum((1/gC[1:]+1/gC[:-1])*(rout[:-1]-rout[1:]))]; ye=core(X[-1]); return t,X,B,uu,rout,ye               # du=2 e^-t/gb_C dt
def stage(x,lo=-.02,hi=.02,tmax=14.):
    """bisection until the critical trajectory has a core below YMIN (resolution limit)"""
    ex=0
    while True:
        p=np.linspace(lo,hi,NB); o,tm=classify(x[:,None]*(1+p),tmax); k=np.where((o[:-1]==-1)&(o[1:]==1))[0]
        if len(k): break
        ex+=1; w=hi-lo; lo,hi=max(lo-w,-.95),hi+w
        if ex>4: return None
    for n in range(12):
        lo,hi=p[k[0]],p[k[0]+1]; q=traj(x,(lo,hi))
        if q[5]*q[4][-1]/q[4][-1]<YMIN: break
        p=np.linspace(lo,hi,NB); o,tm=classify(x[:,None]*(1+p),tmax); k=np.where((o[:-1]==-1)&(o[1:]==1))[0]
        if not len(k): break
    return (lo,hi),q
def hand(q):
    t,X,B,uu,rout,ye=q; ry=np.empty(len(t)); ry[-1]=min(YE*ye,1.)                                                             # ray that is at the core radius at the end, traced back
    for j in range(len(t)-1,0,-1): v=lambda yy,i:yy-np.interp(yy,y,B[i]); h=t[j]-t[j-1]; m=ry[j]-h/2*v(ry[j],j); ry[j-1]=ry[j]-h*(v(m,j)+v(m,j-1))/2
    us=uu[-1]+2*ye*rout[-1]; rem=us-uu; j1=int(np.searchsorted(-rem,-BACK*rem[-1])); return t,X,uu,us,ry,max(j1,1)
def ext(T,ph):
    k=np.where((ph[1:-1]-ph[:-2])*(ph[2:]-ph[1:-1])<0)[0]+1; return T[k],ph[k]
def start(sp):
    q=sp.split(':')
    if q[0]=='rand':
        g=np.random.default_rng(int(q[1])); n=g.integers(1,6); f=lambda r:sum(a*np.exp(-((r-c)/w)**2)*np.cos(k*(r-c)+b) for a,c,w,k,b in zip(g.normal(size=n),g.uniform(0,2.5,n),g.uniform(.2,1.,n),g.uniform(0,4,n),g.uniform(0,6.3,n))); 
        g0=g.bit_generator.state; 
        def f2(r): g.bit_generator.state=g0; return f(r)
        return f2(8*y)
    G=dict(s1B=(240,16,14,.04),s2B=(400,34,14,.02),s3B=(500,36,14,.01)); sys.path.insert(0,F0+'/cone_long_period'); import solver; nm,ph=q[1],float(q[2]); c=np.array([float(v) for v in q[3].split(',')]); size=float(q[4])
    f=D0+'/data/modes_%s_%g.npz'%(nm,ph)
    if not os.path.exists(f):
        import state; n,ne,kk,ep=G[nm]; st=state.St(nm if nm[:2]!='s1' else '../../center_tools/st/'+nm,n=n,ne=ne,k=kk,eps=ep); i0=int(round(ph*n))%n; Q=np.eye(st.s.nx)
        for i in range(n): Q=st.step((i0+i)%n)@Q
        w,V=np.linalg.eig(Q); k=np.argsort(-abs(w))[:8]; V=V[:,k].real; V=V-V[:1]; V/=abs(V).max(0); np.savez(f,x=st.s.x,h=st.at(np.array([i0/n]))[0],V=V,rate=np.log(abs(w[k]))/st.H,D=st.s.o.D)
    z=np.load(f); r=z['rate']; phys=[k for k in range(8) if r[k]>.05]
    H=json.load(open(D0+'/data/spec_%s.json'%nm)); one=1-H['kappa']; phys=[k for k in phys if abs(r[k]-one)>2e-3]
    pert=sum(ck*z['V'][:,k] for ck,k in zip(c,phys[1:])); h=z['h']+size*pert; e=np.arcsinh(z['x']/.05); sp3=mis(e,h,k=5)
    v=sp3(np.arcsinh(np.minimum(PAD*y,1.)/.05)); xo=PAD*y>1; d1=sp3(np.arcsinh(20.),1)/np.sqrt(1+.05**2); d2=(sp3(np.arcsinh(20.),1)-sp3(np.arcsinh(.96/.05),1)/np.sqrt(.96**2+.05**2)*np.sqrt(1.0025))/.04/np.sqrt(1.0025)
    v[xo]=h[-1]+d1*(PAD*y[xo]-1); return v                                                                 # continued outside C by its tangent (C^1): this changes only rays outside C
import json
if __name__=='__main__':
    sp,tag,ns=sys.argv[1],sys.argv[2],int(sys.argv[3]); f=D0+'/data/edge_%s.npz'%tag; T0=0.; S=[]; i0=0
    if os.path.exists(f): zz=np.load(f); x,i0,lr,ser=zz['x'],int(zz['i']),float(zz['lr']),list(zz['ser'])
    else: x=start(sp); lr=0.; ser=[]
    for i in range(i0,ns):
        res=stage(x)
        if res is None: print(tag,'stage',i,'no bracket'); break
        br,q=res; t,X,uu,us,ry,j1=hand(q); j2=j1 if i<ns-1 else len(t)-1
        ser+= [(0.,uu[j]*np.exp(-lr),X[j,0]) for j in range(0,j2)]                                    # stage, central proper time in units of the first radius, phi_c
        ser[-j2:]=[(i,a,b) for _,a,b in ser[-j2:]]; yc=ry[j1]*PAD

        xs=mis(s,X[j1],k=5)(np.arcsinh(np.minimum(yc,1.)*y/eps)); lr2=lr+t[j1]-np.log(min(yc,1.)); print('%s stage %d bracket %.1e dt %.2f sep-time %.2f y_C(0) %.3f | scale -log r_out %.3f'%(tag,i,br[1]-br[0],t[j1],t[-1],ry[0],lr2),flush=True); x=xs; lr=lr2
        np.savez(f+'.tmp.npz',x=x,i=i+1,lr=lr,ser=np.array(ser),us=us*np.exp(-lr)); os.replace(f+'.tmp.npz',f)
    ser=np.array(ser); u=np.zeros(len(ser)); o0=0.; 
    for i in np.unique(ser[:,0]): k=ser[:,0]==i; u[k]=o0+ser[k,1]; o0=u[k][-1]+0*o0
    ph=ser[:,2]; us=o0; T,p=ext(np.arange(len(u)),ph); sw=np.abs(np.diff(p)); print('EDGE',tag,'swings',np.round(sw,3),flush=True)
