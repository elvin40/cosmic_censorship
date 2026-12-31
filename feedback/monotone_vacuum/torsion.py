"""Cone of the regular point q=(t=1,x=0) of Kasner (-1,2,2)/3 (away from t=0), affine cuts lam=const.
W(lam)=8 pi lam + oint thetabar dA, thetabar = expansion along Lb, g(L,Lb)=-2, L=d/dlam. Claim: W'=2 oint |zeta|^2.
Axisymmetric; derivatives in the polar angle are spectral. (4) Schwarzschild cones: area averages from the exact optical equation."""
import numpy as np, json, sys
sys.path.insert(0,'../center'); from kasner_mass import D,fejer
p=np.array([-1/3,2/3,2/3])
def cone(n,lams,sub=400):
    al=(np.arange(n)+.5)*np.pi/n; c1,c=np.cos(al),np.sin(al)
    Y=np.array([np.ones(n),0*al,0*al]); E=lambda t:np.sqrt(c1**2*t**(2/3)+c**2*t**(-4/3))
    f=lambda Y:np.array([E(Y[0]),c1*Y[0]**(2/3),c*Y[0]**(-4/3)]); w=2*np.pi*fejer(n); lam=0; out=[]
    for l in lams:
        h=(l-lam)/sub
        for _ in range(sub):
            a=f(Y);b=f(Y+h/2*a);d=f(Y+h/2*b);e=f(Y+h*d);Y=Y+h/6*(a+2*b+2*d+e)
        lam=l; t,x,r=Y; kt,kx,kr=f(Y); a=t**(-2/3); b=t**(4/3)
        G=lambda U,V:-U[0]*V[0]+a*U[1]*V[1]+b*U[2]*V[2]
        def nab(U,V,dV): # nabla_U V along the curve, 2+1 part
            q=(-1/3)*t**(-5/3)*U[1]*V[1]+(2/3)*t**(1/3)*U[2]*V[2]
            return np.array([dV[0]+q,dV[1]-1/3/t*(U[0]*V[1]+U[1]*V[0]),dV[2]+2/3/t*(U[0]*V[2]+U[2]*V[0])])
        X=np.array([D(t,1),D(x,1),D(r,-1)]); k=np.array([kt,kx,kr]); dk=np.array([D(kt,1),D(kx,1),D(kr,-1)])
        g1=G(X,X); g2=b*r*r
        # Lb: start from time normal n0=(1,0,0), project off X, make null, normalise
        m=np.array([1+0*t,0*t,0*t]); m=m-G(m,X)/g1*X; Lb=m-G(m,m)/(2*G(m,k))*k; Lb=-2*Lb/G(Lb,k)
        dL=np.array([D(Lb[0],1),D(Lb[1],1),D(Lb[2],-1)]); z=.5*G(nab(X,k,dk),Lb)
        thb=G(nab(X,Lb,dL),X)/g1+(2/3/t*Lb[0]+Lb[2]/r); th=G(nab(X,k,dk),X)/g1+(2/3/t*kt+kr/r)
        dA=w*np.sqrt(g1*g2); s2=.5*(G(nab(X,k,dk),X)/g1-(2/3/t*kt+kr/r))**2
        out.append([l,8*np.pi*l+(thb*dA).sum(),2*(z*z/g1*dA).sum(),(th*th*dA).sum()/16/np.pi,dA.sum()/4/np.pi/l**2,(th*thb*dA).sum(),thb.max(),(th*s2*dA).sum(),dA.sum()])
    return np.array(out)
if __name__=="__main__":
    for n in (96,160):
        L=np.array([.05,.1,.2,.3,.5,.7,1,1.4,2,3,4,6,8,10,14,20.]); e=1e-3
        ls=np.sort(np.concatenate([L*(1-e),L,L*(1+e)])); R=cone(n,ls); lo,mid,hi=R[0::3],R[1::3],R[2::3]
        print("n",n,"\n lam   W/(8 pi lam)  W' (num)     2oint z^2     oint th^2/16pi  area/4pi lam^2  2m/R  max thb(>0: outer trapped point)")
        for a,b,c in zip(lo,mid,hi):
            print("%6.2f %12.5e %12.5e %12.5e %.6f %.6f %.5f %.3f"%(b[0],b[1]/8/np.pi/b[0],(c[1]-a[1])/(c[0]-a[0]),b[2],b[3],b[4],1+b[5]/16/np.pi,b[6]),flush=True)
    # Schwarzschild M=1, past cone of a point on r=r0 (static or infalling frame drops out of conformally weighted integrals only; frame: static r0>2)
    from numpy.polynomial.legendre import leggauss
    mu,wm=leggauss(120)
    for r0 in (6.,3.):
        f0=1-2/r0; Eg=np.sqrt(f0); Lz=r0*np.sqrt(1-mu**2); sg=mu.copy()  # unit energy in the static frame
        S=np.array([0*mu+r0,sg*1.0,0*mu,0*mu,1+0*mu,1+0*mu])   # r, rdot, D1,D2, D1',D2'
        F=lambda S:np.array([S[1],Lz**2/S[0]**3-3*Lz**2/S[0]**4,S[4],S[5],3*Lz**2/S[0]**5*S[2],-3*Lz**2/S[0]**5*S[3]])
        h=.002; alive=np.ones(120,bool); print("Schwarzschild r0=",r0," s, <theta^2 dA>/16pi over directions, <dA>/s^2, fraction alive (r>0.05, no conjugate point)")
        for i in range(1,5001):
            a=F(S);b=F(S+h/2*a);c=F(S+h/2*b);d=F(S+h*c);Sn=S+h/6*(a+2*b+2*c+d); alive&=(Sn[0]>.05)&(Sn[3]>0); S=np.where(alive,Sn,S)
            if i in(250,500,1000,2000,4000): s=i*h; dd=(S[4]*S[3]+S[2]*S[5])[alive]; de=(S[2]*S[3])[alive]; print("  %.1f %.6f %.6f %.3f"%(s,(wm[alive]*dd**2/de).sum()/8,(wm[alive]*de).sum()/2/s**2,wm[alive].sum()/2))
