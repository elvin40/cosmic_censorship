"""Time-domain characteristic evolution of polar l>=2 perturbations. Independent of step4 code.
Grid: s with dx/ds = gbar/2 - x, so ingoing null rays are s + T = const and are followed exactly (no advection stencil).
Trapezoidal rule along rays, dT = ds (order 2, A-stable; explicit RK4 was unstable at the center for l=3). The outer end of the grid is given up at the speed of light: no boundary condition is used.
Unknowns f = (xp)_x/x^l, h = (xJ)_x/x^l. Hypersurface equations: product integration with local cubics."""
import numpy as np, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def series(K,n=24):
    k=np.sqrt(K); th=np.zeros(n+2); g=np.zeros(n+2); gb=np.zeros(n+2); g[0]=gb[0]=1; th[1]=k
    m=lambda a,b,j:sum(a[i]*b[j-i] for i in range(j+1))
    for j in range(1,n+1):
        t2=np.array([m(th,th,i) for i in range(j+1)]); g[j]=m(g,t2,j)/j        # x g' = g th^2
        gb[j]=g[j]/(j+1)                                                         # x gb' = g - gb
        # (x-gb/2)(th'+th/x) = (g-gb)th/(2x) - k at order x^j
        q=np.array([(i+2)*th[i+1] if i+1<=j else 0 for i in range(j+1)]); c=(g-gb)[1:]
        th[j+1]=(q[j-1]-sum(gb[i]*q[j-i] for i in range(1,j+1))/2-sum(c[i]*th[j-i] for i in range(j+1) if i<j)/2)/((j+2)/2)
    return th,g,gb
pv=np.polynomial.polynomial.polyval; pd=np.polynomial.polynomial.polyder
class BG:
    def __init__(s,K,smax):
        s.K=K; s.k=k=np.sqrt(K); s.th,s.g,s.gb=series(K); x0=.02
        den=s.gb/2; den[1]-=1; r=np.zeros(20); r[0]=2
        for j in range(1,20): r[j]=-2*sum(den[i]*r[j-i] for i in range(1,j+1))
        s.sc=np.r_[0,r/np.arange(1,21)]; s.s0=pv(x0,s.sc); s.x0=x0
        def rhs(t,y):
            x,th,g,gb,lD=y; D=np.exp(lD); a=(g-gb)/x
            return [D,k-a*th/2-th/x*D,g*th*th/x*D,a*D,a/2-1]
        gb0=pv(x0,s.gb)
        s.sol=solve_ivp(rhs,(s.s0,smax+60/(1-K)*0+1),[x0,pv(x0,s.th),pv(x0,s.g),gb0,np.log(gb0/2-x0)],method='DOP853',rtol=1e-13,atol=1e-15,dense_output=True).sol
        far=solve_ivp(rhs,(s.s0,70),[x0,pv(x0,s.th),pv(x0,s.g),gb0,np.log(gb0/2-x0)],method='DOP853',rtol=1e-13,atol=1e-15); s.xc=far.y[0,-1]
    def x(s,t):
        t=np.atleast_1d(t); o=np.zeros(t.shape); big=t>=s.s0; o[big]=s.sol(t[big])[0] if big.any() else 0
        o[~big]=[0 if q==0 else brentq(lambda z:pv(z,s.sc)-q,0,s.x0*1.01,xtol=1e-17) for q in t[~big]]; return o
    def coef(s,t):
        x=s.x(t); big=t>=s.s0; n=len(t); w,w1,g,a,gb,D=np.zeros((6,n)); z=x[~big]
        w[~big]=pv(z,s.th[1:]); w1[~big]=pv(z,pd(s.th[1:])); g[~big]=pv(z,s.g); a[~big]=pv(z,(s.g-s.gb)[1:]); gb[~big]=pv(z,s.gb); D[~big]=gb[~big]/2-z
        X,th,G,GB,lD=s.sol(t[big]); A=(G-GB)/X; d=np.exp(lD); w[big]=th/X; g[big]=G; a[big]=A; gb[big]=GB; D[big]=d
        w1[big]=((s.k-A*th/2)/d-th/X)/X-th/X**2
        return x,w,w1,g,a,gb,D
def Mop(x,bg,ds,n):
    """Matrix of f -> P, x P' + n P = f, P(x)=x^-n int_0^x y^(n-1) f dy; local cubics in s, stencil never beyond node max(i,3)."""
    N=len(x); W=np.zeros((N,N)); W[0,0]=1/n; tq,wq=np.polynomial.legendre.leggauss(6); tq=(tq+1)/2; wq=wq/2
    tt=((np.arange(1,N)[:,None]-1+tq)*ds); y=bg.x(tt.ravel()).reshape(tt.shape); d=bg.coef(tt.ravel())[6].reshape(tt.shape)
    for i in range(1,N):
        j0=max(i-3,0); nodes=np.arange(j0,j0+4); u=(i-1+tq)
        lag=np.array([np.prod([(u-m)/(j-m) for m in nodes if m!=j],axis=0) for j in nodes])
        W[i,:]=(x[i-1]/x[i])**n*W[i-1,:]; W[i,j0:j0+4]+=(lag*(wq*ds*d[i-1]*(y[i-1]/x[i])**(n-1)/x[i])).sum(1)
    return W
def lagr(sg,s0,ds,n=6):
    j0=int(max(round(s0/ds)-n//2+1,0)); nd=np.arange(j0,j0+n); u=s0/ds
    return nd,np.array([np.prod([(u-m)/(j-m) for m in nd if m!=j]) for j in nd])
def run(K,l,ds,Tend,keep=5.,data=('p','J'),c=.5,wd=.3,samples=(.3,.5,.9),prof=False,core='auto'):
    """Returns times and, per data set and sample point, the series of p, J, Psi0 = r^2 g^2 Psi_0 (times -2), Phi."""
    L=l*(l+1); smax=Tend+keep; N=int(round(smax/ds))+1; S=np.arange(N)*ds; bg=BG(K,smax)
    x,w,w1,g,a,gb,D=[q[:,None] for q in bg.coef(S)]; xc=bg.xc; X=x[:,0]
    M1,Mq,Mu=[Mop(X,bg,ds,n) for n in (l+1,l+2,l-1)]
    ex=np.array([np.prod([(0-m)/(j-m) for m in range(1,6) if m!=j]) for j in range(1,6)])
    def fix(z): z[0]=ex@z[1:6]; return z
    I=np.eye(N); O=np.zeros((N,N)); f=np.hstack([I,O]); h=np.hstack([O,I])       # operators acting on (f,h)
    P=M1@f; J=M1@h; B=M1@(w*(f-P)); q=Mq@(x*(2*w*(f-P)-4*B+4*w*P)-(1-L/2)*(h-J)); U=Mu@(g*q)
    Sv=g*((2+L)*x*B+L*(L-2)/4*J)-L/2*(4*U+g*q); v=M1@Sv
    with np.errstate(all='ignore'): P1=fix((f-(l+1)*P)/x); Z=fix((gb*l*h/2-2*U-g*q)/x)
    Sf=-l*f+gb*l*P1/2-L*P*a/2+a*(f-P)/2+(Sv*w+x*v*w1+v*w+L*U*w)/2; Sh=-l*h+Z+a*(h-J)/2+2*g*B
    pm=np.arange(2*N).reshape(2,N).T.ravel()                                      # interleave nodes
    A=np.zeros((2*N,2*N)); A[0::2]=Sf[:,pm]; A[1::2]=Sh[:,pm]; Id=np.eye(2*N)
    Inv=np.linalg.inv(Id-ds/2*A); Ex=Id+ds/2*A                                    # both causal: node i uses nodes <= max(i,3)
    if core=='auto': core={2:None,3:(6,24,3)}.get(l,(10,30,3))
    if core:                                                                       # center closure for l>=3: first nodes from a least-squares cubic in x
        nc,mc,dg=core; Vd=np.vander(X[:mc]/X[mc],dg+1); Rc=Vd[:nc]@np.linalg.pinv(Vd[nc:])
    y=(X/xc-c)/wd; m=abs(y)<1; bump=np.zeros(N); by=np.zeros(N)
    bump[m]=np.exp(1-1/(1-y[m]**2)); by[m]=bump[m]*(-2*y[m]/(1-y[m]**2)**2)/(wd*xc); F=np.zeros(N); F[m]=(bump+X*by)[m]/X[m]**l
    Y=np.zeros((2*N,len(data)))
    for j,d in enumerate(data): Y[(0 if d=='p' else 1)::2,j]=F
    xl=x**l; rows=[]; bgv=[]
    for sp in samples:
        nd,cf=lagr(S,brentq(lambda t:bg.x(t)[0]-sp*xc,1e-6,smax),ds); G=lambda M:cf@M[nd]
        Hs=np.array([cf@np.gradient(np.eye(len(S))[nd[0]-4:nd[-1]+5],ds,axis=0)[4:-4]])[0]  # H_s, central order 2, for Psi0 only
        H=np.zeros((1,N)); H[0]=Hs; hs=(H@(xl*h))[0]
        dd=G(D)[0]; W_=G(w)[0]; Xp=sp*xc; dJ=G(xl*(h-J))
        rows+=[G(xl*P),G(xl*J),G(xl*U/np.where(x>0,x,1)),dJ,Xp*hs/dd-(W_*Xp)**2*dJ]; bgv.append((W_,G(g)[0],G(gb)[0],Xp))
    Rw=np.array(rows)[:,pm]; nk=2*(int(nd.max())+6); rec=[Rw[:,:nk]@Y[:nk]]
    for it in range(int(round(Tend/ds))):
        n=len(Y); e=Ex[:n,:n]@Y; Y=Inv[:n-2,:n-2]@e[2:]
        if core:
            for o in (0,1): Y[o:2*nc:2]=Rc@Y[2*nc+o:2*mc:2]
        rec.append(Rw[:,:nk]@Y[:nk])
    R=np.array(rec); Ts=np.arange(len(R))*ds; out=[]
    for j in range(len(data)):
        res={}
        for i,sp in enumerate(samples):
            p,JJ,UU,dJ,psi=R[:,5*i:5*i+5,j].T; W_,G_,Gb,Xp=bgv[i]
            JT=np.gradient(JJ,ds,edge_order=2); JT[2:-2]=(JJ[:-4]-8*JJ[1:-3]+8*JJ[3:-1]-JJ[4:])/(12*ds)
            pu=-Xp**2*(UU+(JT+dJ)/2); pr=-Xp*dJ/2
            res[sp]=dict(p=p,J=JJ,Psi0=psi,Phi=p+W_/G_*pu+((W_*Xp+bg.k)/G_-Gb*W_/G_)*pr)
        out.append(res)
    if prof:
        n=len(Y)//2; f,h=Y[0::2],Y[1::2]; xx=xl[:n]; P=M1[:n,:n]@f; JJ=M1[:n,:n]@h
        V=np.vstack([f,h]); full=lambda M:M[:n][:,np.r_[0:n,N:N+n]]@V
        return Ts,out,dict(x=X[:n],xc=xc,D=D[:n,0],w=w[:n,0],w1=w1[:n,0],s=S[:n],F=f*xx,H=h*xx,p=P*xx,J=JJ*xx,v=full(v)*xx*x[:n],b=full(B)*xx*x[:n],g=g[:n,0],gb=gb[:n,0],k=bg.k,U=full(U)*xx/np.where(x[:n]>0,x[:n],1))
    return Ts,out,bg
def slope(T,y,a=4,b=8): m=(T>=a-1e-9)&(T<=b+1e-9); return np.polyfit(T[m],np.log(abs(y[m])),1)[0]
