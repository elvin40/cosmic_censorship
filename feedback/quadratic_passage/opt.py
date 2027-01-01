"""Weights as free positive functions: log w = q-weight + spline(t,asinh X) + b log(1-x).
Functional: kappa(t)=top of the symmetric part of the generator on {beta(p)=0} modulo V_x, beta = exact leading left functional (reference object: uses the computed spectrum).
If mean kappa < lambda_1, then Q=alpha beta^2-N, alpha large, satisfies dQ/dt>=2sQ+delta N at every instant. Minimize mean kappa (L-BFGS, soft maximum, exact gradient). State saved, resumes.
usage: opt.py name nt ne k eps iterations [verify]"""
from quad import *; from scipy.optimize import minimize; from scipy.linalg import eigh
class Opt:
    def __init__(o,nm,nt,ne,k,eps,mt=10,ms=11):
        o.nm=nm; G['tmp']=(G[nm][0],nt,ne,k,eps); b=o.b=Bg('tmp'); n=o.n=b.n; o.mt,o.ms=mt,ms; x=b.x[1:]; o.g=b.Q[1:]; o.F=[b.f(i/n) for i in range(n)]
        S=[]
        for i in range(n): A1,A2=(b.Lp(b.f((i+.5+c)/n)) for c in (-g3,g3)); S.append(expm(b.dt/2*(A1+A2)+np.sqrt(3)/12*b.dt**2*(A2@A1-A1@A2)))
        be=np.zeros(b.N); be[-1]=1.; be=b.Q.copy()
        for r in range(4):
            Be=[None]*n; l=0
            for i in range(n-1,-1,-1): be=S[i].T@be; c=np.linalg.norm(be); l+=np.log(c); be/=c; Be[i]=be[1:].copy()
        o.Be=Be; o.lam=l/b.H; ev=np.eye(b.N)
        for s in S: ev=s@ev
        w=np.linalg.eigvals(ev); o.rates=np.log(np.sort(abs(w))[::-1][:4])/b.H
        X=[x/f['rc'] for f in o.F]; smax=max(np.arcsinh(v[-1]) for v in X); o.smax=smax; o.X=X; t=np.r_[[0]*3,np.linspace(0,1,ms-2),[1]*3]; o.tk=t
        o.Bs=[BSpline(t,np.eye(ms),3)(np.minimum(np.arcsinh(v)/smax,1-1e-12)) for v in X]; o.dBs=[BSpline(t,np.eye(ms),3).derivative()(np.minimum(np.arcsinh(v)/smax,1-1e-12))/smax/np.sqrt(1+v*v)[:,None] for v in X]
        T=np.arange(n)/n; j=np.arange(-3,mt+4); pt=lambda d:np.stack([sum(BSpline.basis_element(np.arange(5)-2.,extrapolate=False).derivative(d)(T*mt-(q+s*mt)) if d else np.nan_to_num(BSpline.basis_element(np.arange(5)-2.,extrapolate=False)(T*mt-(q+s*mt))) for s in (-1,0,1)) for q in range(mt)],1) if not d else np.stack([sum(np.nan_to_num(BSpline.basis_element(np.arange(5)-2.,extrapolate=False).derivative()(T*mt-(q+s*mt))) for s in (-1,0,1)) for q in range(mt)],1)*mt/b.H
        o.Tb,o.dTb=pt(0),pt(1); o.lc=np.log(np.maximum(1-x,1e-12)); o.lc[-1]=o.lc[-2]*1.3; o.x=x
    def phi(o,v,i):
        """log w, its material combination phi_t-(B-x)phi_x at time i; v=(coef mt x ms, b, a0,a1): X^a1 (X^2/(1+X^2))^((a0-a1)/2)"""
        c=v[:-3].reshape(o.mt,o.ms); be,a0,a1=v[-3:]; f=o.F[i]; X=o.X[i]; x=o.x; ld=f['rcd']/f['rc']; tr=f['B'][1:]-x; dl=(a0-a1)/(1+X*X)
        ph=o.Bs[i]@(o.Tb[i]@c)+be*o.lc+a1*np.log(X)+(a0-a1)/2*np.log(X*X/(1+X*X)); xp=o.dBs[i]@(o.Tb[i]@c)     # derivative in X
        cC=tr/np.maximum(1-x,1e-300); cC[-1]=1-f['a'][-1]
        return ph,o.Bs[i]@(o.dTb[i]@c)-ld*X*xp-ld*(dl+a1)-tr*(xp/f['rc']+(dl+a1)/x)+be*cC,cC
    def slice(o,v,i,rho,grad=True):
        ph,mp,cC=o.phi(v,i); f=o.F[i]; r=np.sqrt(o.g)*np.exp(ph/2); K=f['K'][1:,1:]; Kr=K*r[:,None]/r[None]; a,W=f['a'][1:],f['W'][1:]; A=(Kr+Kr.T)/2; m=len(r); A[np.arange(m),np.arange(m)]+=1.5*a*W-.5+.5*mp
        e1=r*f['Vx'][1:]; e1/=np.linalg.norm(e1); e2=o.Be[i]/r; e2/=np.linalg.norm(e2); E=np.stack([e1,e2],1); Gi=np.linalg.inv(E.T@E); AE=A@E; Pm=E@Gi; M=A-AE@Pm.T-Pm@AE.T+Pm@(E.T@AE)@Pm.T-1e4*Pm@E.T; M=(M+M.T)/2
        if not grad: La,Y=eigh(M,subset_by_index=[m-2,m-1]); return La[-1],Y[:,-1],A,r,E,Gi
        La,Y=eigh(M,subset_by_index=[m-8,m-1]); q=np.exp(rho*(La-La[-1])); s=La[-1]+np.log(q.sum())/rho; q/=q.sum(); gn=np.zeros(m); gm=np.zeros(m)
        for l in range(8):
            if q[l]<1e-6: continue
            y=Y[:,l]; Ky=Kr@y; Kt=Kr.T@y; Ay=A@y; co=Gi@(E.T@Ay); gn+=q[l]*(.5*y*Ky-.5*y*Kt-(co[0]*E[:,0]-co[1]*E[:,1])*y); gm+=q[l]*.5*y*y
        return s,gn,gm,cC,La[-1]
    def obj(o,v,rho):
        J=0; g=np.zeros_like(v); hard=0
        for i in range(o.n):
            s,gn,gm,cC,h=o.slice(v,i,rho); J+=s; hard+=h; f=o.F[i]; X=o.X[i]; ld=f['rcd']/f['rc']; tr=f['B'][1:]-o.x; B=o.Bs[i]; dB=o.dBs[i]; a=gn@B+(gm*(-ld*X-tr/f['rc']))@dB; c=gm@B; g[:-3]+=(np.outer(o.Tb[i],a)+np.outer(o.dTb[i],c)).ravel()
            u=1/(1+X*X); L2=.5*np.log(X*X/(1+X*X)); k0=-ld*u-tr/o.x*u; k1=-ld*(1-u)-tr/o.x*(1-u); g[-3]+=gn@o.lc+gm@cC; g[-2]+=gn@L2+gm@k0; g[-1]+=gn@(np.log(X)-L2)+gm@k1
        o.hard=hard/o.n; return J/o.n,g/o.n
if __name__=='__main__':
    nm=sys.argv[1]; o=Opt(nm,int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])); fn=D+'/logs/opt_%s.npy'%nm; v=np.load(fn) if os.path.exists(fn) else np.r_[np.zeros(o.mt*o.ms),1.,2.,-2.]
    print(nm,'nodes',o.b.N,'steps',o.n,'H %.3f'%o.b.H,'rates',np.round(o.rates,3),'from beta %.4f'%o.lam,flush=True)
    if len(sys.argv)>7 and sys.argv[7]=='grad':
        J,g=o.obj(v,8.); 
        for k in (3,40,77,-3,-2,-1): d=np.zeros_like(v); d[k]=1e-4; print(k,g[k],(o.obj(v+d,8.)[0]-o.obj(v-d,8.)[0])/2e-4)
        sys.exit()
    reg=1e-5
    for rho in (3.,10.,30.):
        def F(v): J,g=o.obj(v,rho); return J+reg*(v[:-3]@v[:-3]),g+2*reg*np.r_[v[:-3],0,0,0]
        bd=[(-60,60)]*(len(v)-3)+[(-.9,8.),(.2,6.),(-12.,2.)]; z=minimize(F,v,jac=True,method='L-BFGS-B',bounds=bd,options=dict(maxiter=int(sys.argv[6]),maxcor=20)); v=z.x; np.save(fn,v); o.obj(v,rho); print('  rho %g it %d: mean top %.4f | lambda_1 %.4f lambda_2 %.4f | margin per unit time %+.4f, over H %+.3f | b,a0,a1'%(rho,z.nit,o.hard,o.rates[0],o.rates[1],o.rates[0]-o.hard,(o.rates[0]-o.hard)*o.b.H),np.round(v[-3:],2),flush=True)
