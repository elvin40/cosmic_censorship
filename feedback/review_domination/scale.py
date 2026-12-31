"""Referee check of (H2), (H3) for R_q. Own discretization: finite differences (6-point, biased toward larger y) and local quadrature on y=eps*sinh(s).
Only the stored background h(t,y) is taken from ../domination/data. The perturbation is evolved directly at fixed central time u and fixed r:
 h_u = gb*h_r/2+(g-gb)*theta/(2r), g=exp(int theta^2/r), gb=mean of g; label y=r/r_C(t) of the *background*, t=-log r_C, du/dt=2e^{-t}/gb(C).
No frame change with beta*V is used, so the formula (4.1) of DOMINATION is not an input. usage: scale.py name M eps Nt"""
import os,sys; os.environ.setdefault('VECLIB_MAXIMUM_THREADS','4'); sys.dont_write_bytecode=True
import numpy as np; from scipy.interpolate import make_interp_spline
D0=os.path.dirname(os.path.abspath(__file__)); nm,M,eps,Nt=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
z=np.load(D0+'/../domination/data/%s.npz'%nm); H=float(z['H']); sg=float(z['sg0']); x0=z['x']; hs=z['hs']-z['hs'][:,:1]; n0=len(hs)-1
s=np.linspace(0,np.arcsinh(1/eps),M); ds=s[1]; y=eps*np.sinh(s); y[-1]=1; yi=np.r_[0,1/y[1:]]; jac=eps*np.cosh(s)
def wts(off,order):                      # derivative (order=1) at 0 or integral over [0,1] (order=-1), nodes off
    P=np.vander(off,increasing=True).T; k=np.arange(len(off)); return np.linalg.solve(P,(k==1).astype(float) if order==1 else 1/(k+1.))
Dy=np.zeros((M,M)); I=np.zeros((M,M))
for i in range(M):
    a=min(max(i-2,0),M-6); j=np.arange(a,a+6); Dy[i,j]=wts(j-float(i),1)/ds/jac[i]
for i in range(M-1):
    a=min(max(i-2,0),M-6); j=np.arange(a,a+6); I[i+1]=I[i]; I[i+1,j]+=wts(j-float(i),-1)*ds*jac[j]
A=I*yi[:,None]; A[0,0]=1
# background on the half-step grid: trigonometric in t, spline in s
hb=make_interp_spline(np.arcsinh(x0/eps),hs,k=5,axis=1)(np.minimum(s,np.arcsinh(x0[-1]/eps)))
F=np.r_[hb[:-1],-hb[:-1]] if sg<0 else hb[:-1]; L=len(F); P=H*L/n0; c=np.fft.fft(F,axis=0)/L; k=np.fft.fftfreq(L,1/L); keep=abs(k)<min(L/2-.5,220); c,k=c[keep],k[keep]
t2=np.arange(2*Nt+1)*H/(2*Nt); h=np.vstack([np.real(np.exp(2j*np.pi/P*np.outer(tt,k))@c) for tt in np.array_split(t2,20)]); ht=np.vstack([np.real((np.exp(2j*np.pi/P*np.outer(tt,k))*(2j*np.pi/P*k))@c) for tt in np.array_split(t2,20)])
th=h-h@A.T; g=np.exp((th*th*yi)@I.T); gb=g@A.T; gC=gb[:,-1:]; hy=h@Dy.T; a=g/gb-1; Lq=(a*yi)@I.T
rhs=(gb/gC-y)*hy+(g-gb)*th*yi/gC; r=ht-rhs; r-=r[:,:1]; print(nm,'M',M,'H %.4f'%H,'background residual (relative, sup) %.1e'%(abs(r).max()/abs(rhs-rhs[:,:1]).max()),flush=True)
c1=gb/gC-y; c2=(hy-th*yi)/gC; c3=th*yi/gC; c4=(g-gb)*yi/gC
def op(i,X): i%=2*Nt; X=X.reshape(M,-1); tau=X-A@X; dg=g[i][:,None]*(I@((2*th[i]*yi)[:,None]*tau)); return c1[i][:,None]*(Dy@X)+c2[i][:,None]*(A@dg)+c3[i][:,None]*dg+c4[i][:,None]*tau
def opT(i,Z): i%=2*Nt; w=c4[i][:,None]*Z+(2*th[i]*yi)[:,None]*(I.T@(g[i][:,None]*(c3[i][:,None]*Z+A.T@(c2[i][:,None]*Z)))); return Dy.T@(c1[i][:,None]*Z)+w-A.T@w
dt=H/Nt
def step(i,X): f=lambda j,Y:op(2*i+j,Y); k1=f(0,X); k2=f(1,X+dt/2*k1); k3=f(1,X+dt/2*k2); k4=f(2,X+dt*k3); return X+dt/6*(k1+2*k2+2*k3+k4)
def stepT(i,Z):                          # exact transpose of step (operators at i+H equal those at i, the sign of h drops out)
    f=lambda j,Y:opT(2*i+j,Y); w4=f(2,Z)*dt/6; w3=f(1,Z*dt/3+dt*w4); w2=f(1,Z*dt/3+dt/2*w3); w1=f(0,Z*dt/6+dt/2*w2); return Z+w1+w2+w3+w4
def dA(i,X): i%=2*Nt; X=X.reshape(M,-1); tau=X-A@X; Q=I@((2*th[i]*yi)[:,None]*tau); m=Q-(A@(g[i][:,None]*Q))/gb[i][:,None]; return I@(((1+a[i])*yi)[:,None]*m)
def ker(i,q):                            # row k with k.X = D log R_q [X]
    e=np.array([np.interp(q,Lq[i],row) for row in np.eye(M)]); aq=e@a[i]; w=I.T@e; w=w*(1+a[i])*yi; w=w-g[i]*(A.T@(w/gb[i])); w=(I.T@w)*2*th[i]*yi; return -(w-A.T@w)/aq
V=ht+y*hy; ut=2*np.exp(-t2)/gC[:,0]      # E_tr is V times a positive function; exact solution V/u_t
X=np.random.default_rng(1).normal(size=6)@np.polynomial.chebyshev.chebvander(2*y-1,5).T; X=np.c_[X-X[0],V[0]/ut[0]]
np0=3 if sg<0 else 2; tr=[]; lg=0.
X=X[:,:1]; E=(V[0]/ut[0])[:,None]
for i in range(Nt): E=step(i,E)
e=E[:,0]-E[0,0]; w=V[2*Nt]/ut[2*Nt]; w=w-w[0]; print('exact rate-1 solution E_tr over one %s period: relative error %.1e'%('half' if sg<0 else 'full',abs(e-w).max()/abs(w).max()),flush=True)
for i in range(np0*Nt):
    if i>=(np0-1)*Nt and (i-(np0-1)*Nt)%(Nt//100)==0: tr.append((2*(i-(np0-1)*Nt),X[:,0].copy(),lg))
    X=step(i,X); X-=X[:1]; q=abs(X).max(); X/=q; lg+=np.log(q)
tr.append((2*Nt,X[:,0].copy(),lg)); v0,v1=tr[0][1],tr[-1][1]; sm=np.sign(v0@v1); print('leading rate at fixed (u,r): %.4f sign %+d return error %.1e'%((tr[-1][2]-tr[0][2])/H,sm,abs(sm*v1-v0).max()),flush=True)
np.savez(D0+'/%s_v.npz'%nm,y=y,idx=[c[0] for c in tr],v=[c[1] for c in tr])
sgn=1.; qs=(.03,.05,.1,.15,.2,.3,.45,.7,1.,1.4,1.8,.9*Lq[:,-1].min()); T=[]
for q in qs:
    if q>=Lq[:,-1].min(): continue
    m=np.array([-ker(i,q)@v for i,v,_ in tr]); sup=np.array([abs(v).max() for _,v,_ in tr]); r=np.array([np.interp(q,Lq[i],y) for i in range(0,2*Nt+1,20)]); dl=np.diff(np.log(r))/(20*H/(2*Nt))-1        # d log R_phys/dt, finite difference of the radius itself
    e=np.array([ker(i,q)@V[i]/abs(V[i]-V[i][0]).max() for i in range(0,2*Nt+1,40)])
    s0=np.sign(m.mean()); m=m*s0; T.append((q,s0,m.min(),m.max(),dl.max(),abs(e).max())); print('q %.2f y_q in [%.4f,%.3f] | -DlogR(v)/|v|_0: min %+.4f max %+.4f (H2 %s) | max dlogR_phys/dt %+.3f (H3 %s) | sup|DlogR(E_tr)|/|E_tr|_0 %.2f'%(q,r.min(),r.max(),m.min(),m.max(),'yes' if m.min()>0 else 'NO',dl.max(),'yes' if dl.max()>0 else 'NO',abs(e).max()),flush=True)
print('orientation signs over q:',[int(c[1]) for c in T])
# (H2) on a cone {v+w: |tau_w|<=rho*sup|tau_v|} (norm of the cone K_varpi of CENTER_TOOLS), exact worst case by duality; and after the time lag
S=T[0][1]; q=.1; K=I*yi[None]; res={}; ph=[int(j) for j in np.linspace(0,Nt,13)[:-1]]
vat={i//2:v for i,v,_ in tr}
near=lambda i:min(vat,key=lambda j:abs(j-i))
for lag in (0,.1,.25,.5,1.,1.5):
    n=int(lag*Nt); out=[]
    for p in ph:
        p=near(p); Z=-S*ker(2*p,q)[:,None]; i1=p+(2 if sg<0 else 1)*Nt
        for i in range(i1-1,i1-n-1,-1): Z=stepT(i,Z)
        j=(i1-n)%Nt; j0=near(j) if n else p
        v=vat[j0]; Z=Z[:,0]; tv=v-A@v; kt=Z+K.T@Z; kt[0]=0; out.append(abs(Z@v)/(abs(tv).max()*abs(kt).sum()))
    res[lag]=min(out); print('H2 for R_0.1 on the cone of width rho around v, tested %.2f H later: holds at all 12 phases iff rho < %.4f'%(lag,min(out)),flush=True)
# sign of N[V] near C at phases with theta_C<0 or >0 (Proposition 1 (iii))
mV=[]; 
for i in range(0,2*Nt,40):
    tau=V[i]-A@V[i]; Q=I@(2*th[i]*yi*tau); m=Q-(A@(g[i]*Q))/gb[i]; N=Dy@(y*m); one=[np.all(N[y>=y0]>0) or np.all(N[y>=y0]<0) for y0 in (.9,.5)]; mV.append((np.sign(th[i,-1]),*one))
mV=np.array(mV)
for sgθ in (-1,1): w=mV[mV[:,0]==sgθ]; print('phases with sign theta_C = %+d: %d; N[V] has one sign on [0.9,1]: %d; on [0.5,1]: %d'%(sgθ,len(w),w[:,1].sum(),w[:,2].sum()))
