"""(1) Diagonal value of the memory kernel for four variables: a narrow bump of the variable u (mass M) at y gives after a short time d the value u = d (B/x^2) c_u M just outside. Formulas:
c_p=3[(1+a)th^2-a], c_tau=2(1+a)th^2-1, c_N=(1+a)(2th^2+ka^2)-1-2a, c_m=(1+a)(th^2+ka^2)-ka*sigma/th^2.   (2) counterexample for p at theta(C)=0.  (3) J=average over (0,x): J is totally positive, exp(tJ) is not."""
import sys; from count import *; from scipy.linalg import expm
sys.path[:0]=[D+'/../cone_long_period',D+'/../ladder']; import solver
s0,hst,H=solver.load(D+'/../center_tools/st/s1B'); eps=s0.eps; X=np.r_[eps*np.sinh(np.linspace(0,np.arcsinh(.6/eps),25)),np.linspace(.6,1,41)[1:]]; o=solver.S2(12,eps,np.arcsinh(X/eps)); Ev=s0.o.ev(np.minimum(o.x,1.)); x=o.x; I,Dx,xi=o.I,o.D,o.xi
b=BG.__new__(BG); b.nm,b.lab,b.H,b.n,b.o,b.nx,b.x='s1B','O',H,1,o,len(x),x; at=lambda s:s0.at(hst,np.array([s]))[0]@Ev.T
def fld(s): h=at(s); th,G,B=(f[0] for f in o.fields(h[None])); a=G/B-1; return h,th,a,B,(I@(B*th*xi))/B,x*(Dx@h)
def base(P,s):
    h,th,a,B,ka,sg=fld(s); t=P-o.A@P; Ga=I@(2*th*t*xi); m=Ga-(o.A@((1+a)*B*Ga))/B; return dict(p=Dx@P,tau=t,N=2*th*t-a*m,m=m)
# time of theta(C)=0
ss=np.linspace(0,1,400); tc=np.array([fld(s)[1][-1] for s in ss]); j=np.where(tc[1:]*tc[:-1]<0)[0]; print('theta(C)=0 at t/H =',ss[j]); 
def test(s,y,w,d,vs):
    h,th,a,B,ka,sg=fld(s); f=np.exp(-((x-y)/w)**2); M=w*np.sqrt(np.pi); far=x>.55
    from_=dict(p=lambda f:I@f,tau=lambda f:f+I@(f*xi),N=lambda f:(lambda t:t+I@(t*xi))(np.where(far,(f+a*(I@f)*xi)/np.where(far,2*th,1),0)),m=lambda f:(lambda t:t+I@(t*xi))(np.where(far,(x*(Dx@f)+(1+a)*f)/np.where(far,2*th,1),0)))
    c=dict(p=3*((1+a)*th**2-a),tau=2*(1+a)*th**2-1,N=(1+a)*(2*th**2+ka**2)-1-2*a,m=(1+a)*(th**2+ka**2)-ka*sg/np.where(th==0,1,th)**2)
    b.n=1; E=np.eye(b.nx); K=4; b.at=lambda q:np.array([at((s+(v*d/H))%1.) for v in np.atleast_1d(q)]); b.H=d; E=b.step(0); out=[]
    for v in vs:
        u=base(E@from_[v](f),s+d/H)[v]; yy=y-0*d; k=np.argmin(abs(x-(y+4.5*w))); out.append('%s %+.3f (formula %+.3f)'%(v,u[k]*x[k]**2/(B[k]*d*M),c[v][k])); 
        if v=='p': mn=u[x>y+3.5*w].max()
    return out,mn
for s in (0.,.3,.6):
    for w in (.01,.005,.0025): print('phase %.1f width %.4f'%(s,w),'; '.join(test(s,.8,w,.2*w,('p','tau','N','m'))[0]))
s=ss[j[0]]; r,mn=test(s,.95,.004,.05,('p','tau')); print('theta(C)=0, bump p>0 at .95, after time .05:',r,'largest value of p outside the bump %.2e (<0: one new sign change)'%mn)
n=40; y=np.linspace(-3,0,n); w=np.exp(y); J=np.tril(np.tile(w,(n,1)))*(y[1]-y[0])/w[:,None]; sc=lambda u:int((np.diff(np.sign(u[abs(u)>1e-14]))!=0).sum()); rg=np.random.default_rng(0)
def mx(M): return max(sc(M@u)-sc(u) for u in rg.normal(size=(20000,n))*10**rg.uniform(-4,0,size=(20000,n)))
u=np.zeros(n); u[5]=1; u[12]=-.01; print('J: largest increase of the count over 20000 vectors',mx(J),'| exp(.05 J):',mx(expm(.05*J)),'; example (+,-):',sc(u),'->',sc(expm(.05*J)@u))
