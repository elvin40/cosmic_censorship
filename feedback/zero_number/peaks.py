"""Theorem 1 made visible: data with at most one sign change (one bump, then n narrow peaks of one sign closer to C) whose image has about 2n sign changes. Grid refined near C.
usage: peaks.py name start_phase(0..1)    label of the center"""
import sys; from count import *
sys.path[:0]=[D+'/../cone_long_period',D+'/../ladder']; import solver
nm,ph=sys.argv[1],float(sys.argv[2]); NP=6
def grid(eps):
    X=np.r_[eps*np.sinh(np.linspace(0,np.arcsinh(.3/eps),25)),np.linspace(.3,.86,25)[1:],np.linspace(.86,1,27)[1:]]; return solver.S2(12,eps,np.arcsinh(X/eps))
if nm=='k13':
    b=BG('k13','O'); o0=b.o; h0=b.hs[0]; o=grid(.05); hh=o0.ev(o.x)@h0; b.at=lambda s:np.tile(hh,(len(np.atleast_1d(s)),1)); sg=1
else:
    import state; s0,hst,H=solver.load(D+'/../cone_long_period/st/'+nm if nm[:2]!='s1' else D+'/../center_tools/st/'+nm); b=BG.__new__(BG); b.nm,b.lab,b.H,b.n=nm,'O',H,480; o=grid(s0.eps); Ev=s0.o.ev(np.minimum(o.x,1.)); at0=lambda s:s0.at(hst,s)@Ev.T; b.at=lambda s:np.array([at0(np.array([q%1.]))[0] for q in np.atleast_1d(s)])
b.o=o; b.x=x=o.x; b.nx=len(x); I,Dx,xi=o.I,o.D,o.xi; i0=int(ph*b.n)
def fld(i): h=b.at(np.array([i/b.n])); th,Gg,B=o.fields(h); return th[0],Gg[0]/B[0]-1,B[0]
def base(P,i):
    th,a,B=(f[:,None] for f in fld(i)); X=xi[:,None]; tau=P-o.A@P; Ga=I@(2*th*tau*X); m=Ga-(o.A@((1+a)*B*Ga))/B; return {'p':Dx@P,'tau':tau,'N':2*th*tau-a*m,'m':m}
g=lambda c,w:np.exp(-((x-c)/w)**2); pk=np.linspace(.918,.985,NP); th,a,B=fld(i0); print(nm,'nx',b.nx,'H %.4f'%b.H,'start phase %.2f theta(C) %.3f, min|theta| on [.86,1] %.3f'%(ph,th[-1],abs(th[x>.86]).min()))
psi=dict(p=lambda f:I@f,tau=lambda f:f+I@(f*xi),N=lambda f:(lambda t:t+I@(t*xi))((x>.8)*(f+a*(I@f)*xi)/(2*th+(x<=.8))),m=lambda f:(lambda t:t+I@(t*xi))((x>.8)*(x*(Dx@f)+(1+a)*f)/(2*th+(x<=.8))))
f1,f2=g(.885,.006),sum(g(c,.0022) for c in pk); vs=list(psi); P=np.array([psi[v](f) for v in vs for f in (f1,f2)]).T; P0=P.copy(); b.st=1
for i in range(i0,i0+b.n+1):
    k=(i-i0)/b.n
    if k in (.125,.25,.5,1.):
        lo=.02; L=[]
        for q,v in enumerate(vs):
            U=base(P[:,2*q:2*q+2],i)[v]; W=base(P0[:,2*q:2*q+2],i0)[v]; kk=x>lo; jp=x[abs(U[:,1]).argmax()]; best=(-1,)
            for r in (1,3,10):
                for s in (1,-1):
                    reg=x>.4; c=s*r*np.median(abs(U[reg,0]))/abs(U[:,1]).max()
                    # admissible data: value of the variable is f1+c f2 exactly
                    d=f1+c*f2; z0=len(zeros(d[kk],x[kk],1e-12)[0]); f=(U[:,0]+c*U[:,1])[kk]; z=[len(zeros(f,x[kk],t)[0]) for t in (.03,.01,.001)]
                    if z[1]>best[0]: best=(z[1],z0,z,c,r)
            L.append('%s: data %d -> image %s (tolerances .03,.01,.001; peak coefficient %.2g)'%(v,best[1],best[2],best[3]))
        print('  after %.3f H:'%k,' | '.join(L),flush=True)
    if i<i0+b.n: P=b.step(i)@P; P-=P[:1]; 
