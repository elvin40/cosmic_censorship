"""Past cone N={|y|=R(theta)} of a solution, outgoing expansion theta_L of invariant sections s=sigma(theta), identity on N."""
from inv import *
from scipy.optimize import least_squares,minimize
def chebD(n,a=0,b=np.pi):
    k=np.arange(n); x=np.cos(np.pi*k/(n-1)); c=np.r_[2,np.ones(n-2),2]*(-1)**k; X=np.tile(x,(n,1)).T; D=np.outer(c,1/c)/(X-X.T+np.eye(n)); D-=np.diag(D.sum(1))
    t=(x+1)/2*(b-a)+a; w=np.zeros(n); N=n-1     # Clenshaw-Curtis
    for i in range(n): w[i]=2/N*(1-sum((1 if 2*j==N else 2)/(4*j*j-1)*np.cos(2*np.pi*i*j/N) for j in range(1,N//2+1)))
    w[0]/=2;w[-1]/=2; return t,D*2/(b-a),w*(b-a)/2
class Cone:
    def __init__(C_,S,c,deg=20,nt=49):
        C_.S=S;C_.c=c; t,D,w=chebD(nt); C_.t,C_.D,C_.w=t,D,w; u=np.cos(t); C_.u=u; P=np.polynomial.legendre.legvander(u,deg); C_.P=P
        dP=np.stack([np.polynomial.legendre.legval(u,np.polynomial.legendre.legder(np.eye(deg+1)[k])) if k else 0*u for k in range(deg+1)],1)*(-np.sin(t))[:,None]
        zz=np.linspace(0,1,2001); V=[(S.B.jets(0*zz,q*zz)@c)[:,0] for q in (1,-1)]
        r0=[zz[np.argmax(v>0)] if (v>0).any() else 1. for v in V]; b0=np.zeros(deg+1); b0[0]=(r0[0]+r0[1])/2; b0[1]=(r0[0]-r0[1])/2; C_.poles=r0
        def res(b):
            R=P@b; Rt=dP@b; g=full(S.B.jets(R*np.sin(t),R*u)@c); F=np.stack([0*t,np.sin(t)-Rt/R*u,0*t,u+Rt/R*np.sin(t)],1); G=np.linalg.inv(g); return np.einsum('pa,pab,pb->p',F,G,F)
        best=None
        for sc in (1,.9,.8,.95):
            q=least_squares(res,b0*sc+0,x_scale=1/(1+np.arange(deg+1))**2,max_nfev=200)
            if best is None or q.cost<best.cost: best=q
            if q.cost<1e-12: break
        b=best.x; C_.b=b; C_.err=np.abs(res(b)).max(); R=P@b; Rt=dP@b; C_.R=R
        x=R*np.sin(t); z=R*u; W,g,Gam=riem_all(S.B.jets(x,z)@c); C_.g=g; C_.G=np.linalg.inv(g); C_.Gam=Gam; C_.x=x; C_.z=z
        o=0*t; C_.F=np.stack([o,np.sin(t)-Rt/R*u,o,u+Rt/R*np.sin(t)],1); C_.dy=np.stack([o,Rt*np.sin(t)+R*u,o,Rt*u-R*np.sin(t)],1); C_.ddy=D@C_.dy; C_.grth=np.stack([o,u/R,o,-np.sin(t)/R],1)
    def section(C_,sig):
        """sig: values sigma(theta). returns theta_L (with L tau=1 family normalisation), kappa, zeta^2, dA weights"""
        t=C_.t; D=C_.D; st=D@sig; stt=D@st; o=0*t; g,G,Gam=C_.g,C_.G,C_.Gam; ip=lambda a,b:np.einsum('pa,pab,pb->p',a,G,b)
        dG=-st[:,None]*C_.grth; dG[:,0]+=1; e1=C_.dy.copy(); e1[:,0]=st; d11=C_.ddy.copy(); d11[:,0]=stt
        FG=ip(C_.F,dG); L=2*dG-(ip(dG,dG)/FG)[:,None]*C_.F; Lb=-np.einsum('pab,pb->pa',G,C_.F)/FG[:,None]
        g11=np.einsum('pa,pab,pb->p',e1,g,e1); xs=np.where(C_.x>1e-12,C_.x,1)
        e2=np.zeros_like(e1); e2[:,2]=1                                     # e_phi/x
        g22=np.einsum('pa,pab,pb->p',e2,g,e2); g12=np.einsum('pa,pab,pb->p',e1,g,e2)
        G2=lambda a,b:np.einsum('pcde,pd,pe->pc',Gam,a,b)
        a11=d11+G2(e1,e1); lx=np.where(C_.x>1e-12,L[:,1]/xs,0)              # L.(d_phi e_phi)/x^2=-L_x/x
        a22=np.einsum('pc,pc->p',L,G2(e2,e2))-lx
        a12=np.einsum('pc,pc->p',L,G2(e1,e2)+np.stack([o,o,C_.dy[:,1]/xs,o],1))
        det=g11*g22-g12**2; th=-(g22*np.einsum('pc,pc->p',L,a11)+g11*a22-2*g12*a12)/det
        # poles: extrapolate from neighbours by polynomial fit
        fix=lambda f:np.r_[f[1:4]@np.array([15,-10,3])/8*0+np.polyval(np.polyfit(t[1:7]-t[0],f[1:7],5),0),f[1:-1],np.polyval(np.polyfit(t[-7:-1]-t[-1],f[-7:-1],5),0)]
        th=fix(th)
        dL=D@L; lam=np.stack([o,-L[:,2]/xs,L[:,1]/xs,o],1)                  # (d_phi L)/x at phi=0
        z1=.5*(np.einsum('pc,pc->p',Lb,dL)-np.einsum('pc,pdec,pe,pd->p',Lb,Gam,e1,L)); z2=.5*(np.einsum('pc,pc->p',Lb,lam)-np.einsum('pc,pdec,pe,pd->p',Lb,Gam,e2,L))
        ze2=fix((g22*z1**2-2*g12*z1*z2+g11*z2**2)/det)
        Y=Lb.copy(); Y[:,0]+=1                                              # Lb=-K+Y
        yt=np.einsum('pa,pab,pb->p',Y,g,e1); yf=np.einsum('pa,pab,pb->p',Y,g,e2); Yt=(g22*yt-g12*yf)/det; Yf=(g11*yf-g12*yt)/det
        dLb=D@Lb; acc=Yt[:,None]*dLb+Yf[:,None]*np.stack([o,-Lb[:,2]/xs,Lb[:,1]/xs,o],1)+G2(Lb,Lb)
        kap=fix(-.5*np.einsum('pc,pc->p',L,acc)); dA=C_.w*np.abs(np.sqrt(np.maximum(det,0))*C_.x)*2*np.pi
        return th,kap,ze2,dA
    def report(C_,opt=True,m=8):
        th,k,z,dA=C_.section(0*C_.t); r=dict(cone_err=float(C_.err),lhs=float((-k*th*dA).sum()),rhs=float(8*np.pi-2*(z*dA).sum()),area=float(dA.sum()),min_thL_s0=float(th.min()),kappa_poles=[float(-k[0]),float(-k[-1])],R_pole=float(C_.R[0]),R_eq=float(C_.R[len(C_.R)//2]))
        if opt:
            M=C_.P[:,1:m+1]; f=lambda q,p:(lambda e:(np.log(np.mean(np.exp(e-e.max())))+e.max())/p)(np.nan_to_num(-p*C_.section(M@q)[0],nan=1e3,posinf=1e3,neginf=1e3))
            q=np.zeros(m)
            for p in (2,6,20,60):
                q=minimize(f,q,args=(p,),method='BFGS',options=dict(maxiter=150)).x
            th=C_.section(C_.P[:,1:m+1]@q)[0]; r.update(max_min_thL=float(th.min()),thL_range=[float(th.min()),float(th.max())],sig=[float(v) for v in q])
        return r
if __name__=='__main__':
    S=Solver(6,True); C0=Cone(S,S.fit(cone(4/3,1/3,.75*1.6,3*1.6)),deg=24,nt=65); print(C0.report())
    S=Solver(4); print('flat',Cone(S,S.fit(FLAT)).report())
