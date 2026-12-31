"""CONVEX_PROOF_2: (A1) DK[X]=-k, (A2) kappa=int R ds, (A3) e^K=int exp(int Theta^2/r), involution, (A4) a^3 b coefficient, (A5) exponent of v_*(s)."""
from s4 import *;from scipy.interpolate import CubicSpline as CS
cs=lambda f,x:np.r_[0,CS(x,f).antiderivative()(x)[1:]]
def geom(x,h):
    """k,B,B_x,theta,h_x,A,g/gbar1 on [0,1]"""
    c=CS(x,h);hx=c(x,1);ph=np.r_[h[0],cs(h,x)[1:]/x[1:]];th=h-ph;A=cs(np.r_[0,th[1:]**2/x[1:]],x);g=np.exp(A);gb=np.r_[1,cs(g,x)[1:]/x[1:]];I=cs(g*th**2,x);Bx=np.r_[0,I[1:]/x[1:]**2]/gb[-1];return g[-1]/gb[-1]-1,gb/gb[-1],Bx,th,hx,A,g,gb
def Zf(x,h):
    k,B,Bx,th,hx,A,g,gb=geom(x,h);w=cs(2*A*g,x)[-1]/gb[-1]                       # d log gb1
    Id=cs(g*th**2*(2+2*A),x);Bd=np.r_[0,Id[1:]/x[1:]**2]/gb[-1]-Bx*w;Bdi=cs(Bd,x);Bdi=Bdi-Bdi[-1];Dk=2*(1+k)*cs((A[-1]-A)*g,x)[-1]/gb[-1]
    return Bdi*hx+Bd*th,Dk,cs(th**2,x)[-1],(B-x)*hx+Bx*th,k
def dK(h,f,N): v,vp=lin(1.,N);return run(v,vp,ser(h,f),False,False)[2][1,-1]
def R(x,h):
    Z,Dk,T,X,k=Zf(x,h);z=dK(h,Z,len(x));return Dk+z,z,Dk,T
if __name__=='__main__':
    F={'v':lambda x:x,'pulse':lambda x:x*np.exp(-((x-.4)/.12)**2),'pair':lambda x:np.exp(-((x-.33)/.1)**2)-.7*np.exp(-((x-.67)/.08)**2),'osc':lambda x:np.sin(18*x)*np.exp(-((x-.5)/.2)**2)}
    for n,f in F.items():
        for s in (.5,.95):
            o=[]
            for N in (201,401,801):
                x,vp=lin(1.,N);h=f(x);t0=thr(x,vp,h) if N==201 else t0;h=s*t0*h;Z,Dk,T,X,k=Zf(x,h);o.append(dK(h,X,N)+k)
            # kappa = int R ds : take cones y from an s4 run, resample
            N=801;x,vp=lin(1.,N);h=s*t0*f(x);KK,HH,Kc,_=run(x,vp,ser(h,h),False,True,True);V=[]
            for y in np.r_[np.linspace(0,.87,30),.9,.92,.94,.96,.98]:
                i=int(round(y*(N-1)/2));j=np.arange(2*i,N);lam=np.exp(-KK[i,0,j]);r=cs(lam,x[j]);X=np.linspace(0,1,401);q=CS(r/r[-1],HH[i,0,j])(X);V.append((-np.log(r[-1]),*R(X,q)))
            V=np.array(V);I=CS(V[:,0],V[:,1]).integrate(0,V[-1,0]);tail=V[-1,1]/2   # R ~ e^{-2s} at the end
            print(n,s,'DK[X]+k at 201,401,801: %.1e %.1e %.1e (k %.3g)'%(*o,k),'| int R ds %.6f + tail %.1e, kappa %.6f, s up to %.2f'%(I,tail,Kc[1,-1],V[-1,0]),'min R/(2T) %.4f, min DK[Z]/(2T) %.4f'%((V[:,1]/2/V[:,4]).min(),(V[:,2]/2/V[:,4]).min()),flush=True)
