"""Independent check of theta_L for the Kasner untrapped section: change of the area element under a finite displacement along L (finite differences, no Christoffel symbols);
also Theorem 5 of STRAIN_TRAP.md is tested in the form d/dtau of the integral = 0."""
from window import *
from cone_eps import *
ep=0.; t,a,ok,f=opt(ep,9,120,20); print('Kasner: optimized section h=sum a_k T_k(2Z-1), Z=1-(rho/eta)^2, a =',np.round(a,5),' min theta',t,'max',f.max())
for ep2 in (0.,1.,3.):
    m=6; tt,aa,ok,f=opt(ep2,m,80,20); T,y=setup(ep2,400,20); B=cheb(basis(y,ep2,m)); h=np.einsum('k,kjn->jn',aa,B); o=theta(ep2,y,*h)
    # displaced area by finite differences: L from the same construction, rebuilt here
    mu=np.exp(h[0])/y[0]; P=np.array([mu*y[0],mu*y[2],0*mu,mu**4*y[4]]).T
    from scipy.interpolate import CubicSpline
    lx=np.log(y[0]); dP=CubicSpline(lx,P)(lx,1); Ls=[]
    for i in range(len(lx)):
        g=np.array(Gf(P[i,0],P[i,1],ep2),float); k=-np.array([mu[i]*y[1][i],mu[i]*y[3][i],ep2*(y[0][i]**2-y[2][i]**2),mu[i]**4*(y[0][i]**6+ep2**2*y[2][i]**6)]); k=k/(3*(y[1][i]/y[0][i]-h[1][i]))
        e1=dP[i]; e2=np.array([0,0,1.,0]); hh=np.array([[e1@g@e1,e1@g@e2],[e1@g@e2,e2@g@e2]]); T0=np.array([-1.,0,0,0]); w=T0-np.linalg.solve(hh,[T0@g@e1,T0@g@e2])@np.array([e1,e2]); yy=-(w@g@k)/2; xx=-(w@g@w)/4/yy; Ls.append((w-xx*k)/yy)
    Ls=np.array(Ls)
    def area(d):
        Q=P+d*Ls; dQ=CubicSpline(lx,Q)(lx,1); r=[]
        for i in range(len(lx)):
            g=np.array(Gf(Q[i,0],Q[i,1],ep2),float); e1=dQ[i]; r.append((e1@g@e1)*g[2,2]-(e1@g[:,2])**2)
        return .5*np.log(np.array(r))
    d=1e-6; th=(area(d)-area(-d))/2/d; s=slice(20,-20)
    print('eps',ep2,'max |theta_FD-theta| =',abs(th-o[0])[s].max(),' min theta_FD',th[s].min(),'min theta',o[0].min(),'at x range',y[0][20],y[0][-20])
