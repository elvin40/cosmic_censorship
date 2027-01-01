"""Piecewise quadratic cone. Rest of the half period [tau_x,tau_e+H]: instant form; passage [tau_e,tau_x]: one operator P. One explicit weight for all solutions (explicit.py: eta=1, shift 0, core -0.5, Z=2.08H), no fit to modes.
(1) budget with the exact left functional beta: lambda_1 H-[int kappa dt over the rest + log norm of P on ker beta].
(2) axes given by the background: (h) <h_x,.> in this weight at each time; (t) l_t = adjoint solution that ends as <h_x,.> at the join tau_e. Cone {N(p)<=l(p)^2/G}. Largest G is propagated: rest by the instant inequality (ODE), passage by the matrix inequality (nxt). gain=log(G returned/G)>0: strictly invariant.
usage: piece.py name nt ne k eps tau_e tau_x [bg]   (nt steps per half period)"""
from opt import *; from limitgap import zeros,jve_log; import quad
def lw(b,f,Z,mu,eta=1.,kc=-.5,fx=1.):
    x=b.x[1:]*fx; X=x/f['rc']; Lc=-np.log(f['rc']); q=np.clip((eta-np.log(x))/(Lc+eta),1e-12,1-1.5/Z); z=Z*np.sqrt(q); U=Z*Z/(6*(Lc+eta)); r=(2*mu+1)*np.log(z)+jve_log(mu,z)-jve_log(mu+1,z); return 3*np.log(x)+r-(2*mu+1)*np.log(U)+kc*np.log(X*X/(1+X*X))+np.log(np.maximum(1.0001-x,1e-12))
def trust(A,b,sgn=1):
    """max over |v|=1 of v.Av+b.v"""
    La,U=eigh(A); c=U.T@b; t=La[-1]; hi=np.linalg.norm(c)/2+1e-14; lo=1e-14
    for _ in range(70):
        q=(lo+hi)/2
        if ((c/2)**2/(t+q-La)**2).sum()>1: lo=q
        else: hi=q
    w=c/2/(t+hi-La); w/=np.linalg.norm(w); return U@w,t+hi
class Pw(Opt):
    def __init__(o,nm,nt,ne,k,eps,te,tx,Zc=2.08):
        super().__init__(nm,nt,ne,k,eps); b=o.b; n=o.n; zz=np.array([zero(b,o.F[i])/o.F[i]['rc'] for i in range(n)]); j=[i for i in range(n) if zz[i-1]>1>=zz[i]][0]; tf=(j-1+(zz[j-1]-1)/(zz[j-1]-zz[j]))*b.dt; o.tau=lambda i:i*b.dt-tf; o.ix=int(round((tf+tx)/b.dt)); o.ie=int(round((tf+te)/b.dt))+n       # rest: steps ix..ie-1; passage ie..ix+n-1
        o.Z=Zc*b.H; o.mu=zeros(o.Z)[0]; o.W=[lw(b,f,o.Z,o.mu) for f in o.F]; o.c0=max(w.max() for w in o.W); o.S=[expm(b.dt/2*(A1+A2)+np.sqrt(3)/12*b.dt**2*(A2@A1-A1@A2)) for A1,A2 in ((b.Lp(b.f((i+.5-g3)/n)),b.Lp(b.f((i+.5+g3)/n))) for i in range(n))]
    def mp(o,i):
        b=o.b; f=o.F[i]; h=1e-5; ds=1e-3; d=ds/b.H; fp,fm=b.f(i/o.n+d),b.f(i/o.n-d); return (lw(b,fp,o.Z,o.mu)-lw(b,fm,o.Z,o.mu))/(2*ds)-(f['B'][1:]-o.x)*(lw(b,f,o.Z,o.mu,fx=1+h)-lw(b,f,o.Z,o.mu,fx=1-h))/(2*h*o.x)
    def fr(o,i):
        i%=o.n; f=o.F[i]; r=np.sqrt(o.g)*np.exp((o.W[i]-o.c0)/2); e=r*f['Vx'][1:]; e/=np.linalg.norm(e); return f,r,e
    def sym(o,i):
        i%=o.n; f,r,e=o.fr(i); K=f['K'][1:,1:]; Kr=K*r[:,None]/r[None]; m=len(r); A=(Kr+Kr.T)/2; A[np.arange(m),np.arange(m)]+=1.5*f['a'][1:]*f['W'][1:]-.5+.5*o.mp(i); return f,r,e,A
    def cut(o,A,E): Q=np.linalg.qr(E)[0]; AE=A@Q; M=A-AE@Q.T-Q@AE.T+Q@(Q.T@AE)@Q.T-1e4*Q@Q.T; return (M+M.T)/2
    def kap(o,i,l): f,r,e,A=o.sym(i); M=o.cut(A,np.stack([e,l/r],1)); return eigh(M,subset_by_index=[len(r)-1]*2,eigvals_only=True)[0]
    def ell(o,i):
        """density of <h_x,.> modulo V_x at time i"""
        f,r,e=o.fr(i); u=r*f['hx'][1:]; u=u-(u@e)*e; return u*r      # l(p)=sum (r u) p
    def P(o):
        Q=np.eye(o.b.N)
        for i in range(o.ie,o.ix+o.n): Q=o.S[i%o.n]@Q
        return Q
    def passop(o,le,lx,m=70):
        """orthonormal data at entry; s2,a,c for nxt with functionals le, lx (unnormalized densities)"""
        b=o.b; fe,re,ee=o.fr(o.ie); fx,rx,ex=o.fr(o.ix); Bs=splines(b,m,2*fe['rc']); Z=re[:,None]*Bs[1:]; Z=Z-np.outer(ee,ee@Z); U,s,Vt=np.linalg.svd(Z,full_matrices=False); k=s>1e-7*s[0]; T=Bs@(Vt[k].T/s[k]); S1=(o.P()@T)[1:]; S2=rx[:,None]*S1; S2=S2-np.outer(ex,ex@S2); return U[:,k],S1,S2,T
    def setup(o,J):
        """axis = adjoint solution that ends as <h_x,.>_w at the join J+n (J inside the rest), carried back over one half period"""
        n=o.n; o.J=J; L=o.L={J+n:o.ell(J)}
        for i in range(J+n-1,J-1,-1): L[i]=(o.S[i%n].T@np.r_[0,L[i+1]])[1:]
        o.D={}; o.Q={}
        for i in list(range(J,o.ie))+list(range(o.ix+n,J+n)):
            f,r,e,A=o.D[i]=o.sym(i); l=L[i]/r; l=l-(l@e)*e; u=l/np.linalg.norm(l); Au=A@u; o.Q[i]=(o.cut(A,np.stack([e,u],1)),Au-(Au@e)*e-(Au@u)*u,u,u@Au)
    def nl(o,i): f,r,e=o.fr(i); l=o.L[i]/r; l=l-(l@e)*e; return np.linalg.norm(l),l/np.linalg.norm(l)
    def go(o,y,i0,i1,sub=2):
        """instant inequality for the exact adjoint axis: G=gamma|l|^2, (log G)'=-2 max{y.Ay: cos^2(y,u)=gamma}"""
        dt=o.b.dt
        for i in range(i0,i1):
            M,Au,u,uu=o.Q[i]; G=y+2*np.log(o.nl(i)[0]); G1=2*np.log(o.nl(i+1)[0]); G0=G-y
            for q in range(sub):
                g=np.exp(y); v,_=trust((1-g)*M,2*np.sqrt(g*(1-g))*Au); G+=-2*(g*uu+2*np.sqrt(g*(1-g))*(Au@v)+(1-g)*(v@(M@v)))*dt/sub; c=(q+1)/sub; y=min(G-(1-c)*G0-c*G1,-1e-5)
                if y<-14: return -99.
        return y
def tilt(y,c):
    """largest gamma' with cone(u,gamma) inside cone(u',gamma'), c=cos(u,u')"""
    t=np.arccos(np.exp(y/2))+np.arccos(min(abs(c),1.)); return 2*np.log(np.cos(t)) if t<np.pi/2 else -99.
def close(o,m=70,GS=(.01,.02,.04,.06,.08,.1,.13,.16,.2,.25,.3,.4,.5,.6,.7,.8,.9)):
    """gamma just after the join (axis l at J) -> tau_e -> tau_x -> J+n -> join; gain over one half period"""
    n=o.n; le,lx=o.L[o.ie],o.L[o.ix+n]; Q0,S1,S2,T=o.passop(None,None,m); ue=o.nl(o.ie)[1]; ux=o.nl(o.ix+n)[1]; s2,U=np.linalg.eigh(S2.T@S2); s2=np.maximum(s2,1e-300); a=U.T@(S2.T@ux); c=U.T@(Q0.T@ue); n0,u0=o.nl(o.J); f=o.ell(o.J); fr=o.fr(o.J); w=f/fr[1]; w=w-(w@fr[2])*fr[2]; nw=np.linalg.norm(w); cj=(w@u0)/nw; best=(-99.,)
    for g in GS:
        y1=o.go(np.log(g),o.J,o.ie); 
        if y1<-13: continue
        y2=quad.nxt(s2,a,c,np.exp(y1))[0]
        if y2<-13: continue
        y3=o.go(y2,o.ix+n,o.J+n); y4=tilt(y3,cj) if y3>-13 else -99.
        if y4-np.log(g)>best[0]:
            th=np.arccos(np.exp(y3/2)); gr=np.log(n0/nw*np.cos(th+np.arccos(abs(cj)))/np.cos(th))/o.b.H if y4>-90 else np.nan; best=(y4-np.log(g),g,*np.exp([y1,y2,y3,y4]),gr)
    return cj**2,best
if __name__=='__main__':
    nm=sys.argv[1]; te,tx=map(float,sys.argv[6:8]); o=Pw(nm,int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),te,tx,float(os.environ.get('ZC',2.08))); n=o.n; b=o.b; H=b.H
    un=lambda i,l:(lambda q:q/np.linalg.norm(q))((lambda v,e:v-(v@e)*e)(l/o.fr(i)[1],o.fr(i)[2]))
    ka=np.array([o.kap(i,o.Be[i%n]) for i in range(o.ix,o.ie)]); Q0,S1,S2,T=o.passop(None,None); c=Q0.T@un(o.ie,o.Be[o.ie%n]); c/=np.linalg.norm(c); C=S2-np.outer(S2@c,c); pn=np.log(np.linalg.norm(C,2)); I=ka.sum()*b.dt
    print('%s H %.3f entry %.2f exit %.2f, passage %d of %d steps, Z %.2f mu %.2f; rates %s | budget with beta: rest %.3f + passage %.3f = %.3f, lambda_1 H %.3f, lambda_2 H %.3f: margin %+.3f'%(nm,H,o.tau(o.ie-n),o.tau(o.ix),o.ix+n-o.ie,n,o.Z,o.mu,np.round(o.rates[:3],3),I,pn,I+pn,o.rates[0]*H,o.rates[1]*H,o.rates[0]*H-I-pn),flush=True)
    for fr in (() if os.environ.get('BUDGET') else (.25,.4,.55,.7,.85)):
        J=o.ix+int(fr*(o.ie-o.ix)); o.setup(J); cj,B=close(o); print('   join at %.2f of the rest (tau %+.2f, zeros of theta %s): cos^2(h_x, transported axis) %.3f | gain %.2f'%(fr,o.tau(J),zero(b,o.F[J%n])>0,cj,B[0]),'| gamma: start %.3f, entry %.3f, exit %.3f, before join %.3f, after %.3f, rate>= %.2f'%B[1:] if len(B)>1 else '',flush=True)
