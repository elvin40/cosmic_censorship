"""ROUTE_TRAP Theorem A on the periodic cone of echoing solution 2, with its smooth naked exterior as background.
delta = theta1-theta2 at equal sigma, all differences formed as exact polynomials; rays of solution 1. Stops when a1>200 (trapped sphere about to form).
args: N(rays) dt"""
import sys,os,numpy as np,numba as nb
F=os.path.dirname(os.path.abspath(__file__));N=int(sys.argv[1]);dt=float(sys.argv[2]);os.chdir(F+'/../second');sys.path.insert(0,F+'/../second')
from numpy.polynomial import chebyshev as Ch
from scipy.interpolate import CubicSpline
import exterior as X
from load import load,ser
s,u=load('sol/second_K64.npz');H=float(u[-1]);A,Nn,Fo,_=s.split(u);c=[[z[:,0] for z in q] for q in s.cone(Fo[:,None],u[-1],14)[:4]]
w,L=X.ext(s,u,rtol=1e-10,etam=3.);n=s.nt;S0=.35;M=28
xc=S0*(1+np.cos(np.pi*(np.arange(80)+.5)/80))/2;th=np.zeros((n,80))
sg=np.array([y[4] for _,y in L]);tt=np.array([y[0]-y[1] for _,y in L])
for i in range(n):
    f=CubicSpline(sg[:,i],tt[:,i]);y=1-np.exp(xc);sr=ser([q[i] for q in c[0]],y)-ser([q[i] for q in c[1]],y);th[i]=np.where(xc<sg[2,i]+1e-3,sr,f(xc))
assert sg[-1].min()>S0
V=Ch.chebvander(2*xc/S0-1,M);cf=np.linalg.lstsq(V,th.T,rcond=None)[0].T            # n x (M+1); antiperiodic in t with half period H
ac=c[2][0]/c[3][0]-1;thc=c[0][0]-c[1][0];full=lambda f,sgn:np.r_[f,sgn*f]
k=np.fft.fftfreq(2*n,1/(2*n));dd=lambda f:np.real(np.fft.ifft(1j*k*np.pi/H*np.fft.fft(f,axis=0),axis=0))
aF,tF=full(ac,1),full(thc,-1);zF=dd(tF)-aF*tF;chk=dd(aF)-(1+aF)*(aF-zF**2);print('H',H,'<a>',ac.mean(),'cone law residual %.1e of %.1e'%(abs(chk).max(),abs(dd(aF)).max()))
C=np.concatenate([cf,-cf]);cC=np.fft.fft(C,axis=0)/(2*n);ca=np.fft.fft(aF)/(2*n);cz=np.fft.fft(zF)/(2*n)
def bg(t): e=np.exp(1j*k*np.pi*t/H);return np.real(e@cC),float(np.real(e@ca)),float(np.real(e@cz))
@nb.njit
def cheb(c,x):
    b1=b2=0.
    for j in range(len(c)-1,0,-1): b1,b2=2*x*b1-b2+c[j],b1
    return x*b1-b2+c[0]
@nb.njit
def rhs(s,d,ct,cd,a0,z0,S0,al,out,m):
    """integrate background a,z,l=log W and differences Da,Dz,Dl from sigma=0; out rows: rate of s, rate of d"""
    a=a0;z=z0;l=0.;Da=Dz=Dl=0.;sp=0.;T=cheb(ct,-1.);e=0.
    for i in range(m):
        h=s[i]-sp;U=cheb(ct,2*s[i]/S0-1);g=d[i]
        if i==0:                                         # power law delta ~ sigma^alpha below the first ray
            Da=(1+a0)*(2*T*g*h/(al+1)+g*g*h/(2*al+1));Dz=-g*h/(al+1);Dl=0.;a+=h*(1+a)*(T*T-a);z+=h*(-a0*z0-T);l+=h*(a0-1)
        else:
            p=lambda a,z,Da,Dz,T,e:((1+a)*(T*T-a),-a*z-T,a-1,Da*((T+e)**2-a-Da)+(1+a)*(e*(2*T+e)-Da),-Da*(z+Dz)-a*Dz-e,Da)
            q=p(a,z,Da,Dz,T,e);r=p(a+h*q[0],z+h*q[1],Da+h*q[3],Dz+h*q[4],U,g)
            a+=h*(q[0]+r[0])/2;z+=h*(q[1]+r[1])/2;l+=h*(q[2]+r[2])/2;Da+=h*(q[3]+r[3])/2;Dz+=h*(q[4]+r[4])/2;Dl+=h*(q[5]+r[5])/2
        if not a+Da<200: return i
        W=np.exp(l);dW=W*np.expm1(Dl);R=(a+Da)*g+Da*U+Dz                                  # a1 th1+z1-(a2 th2+z2)
        out[0,i]=1-W-dW;out[1,i]=(W+dW)*R+dW*(a*U+z)+dW*cheb(cd,2*s[i]/S0-1);sp=s[i];T=U;e=g
    return m
def run(eps,al,Tm,smin):
    s=np.geomspace(smin,S0,N);d=eps*s**al;t=0.;m=N;j0=None;hist=[]
    B=lambda t:(lambda q:(np.ascontiguousarray(q[0]),np.ascontiguousarray(Ch.chebder(q[0])*2/S0),q[1],q[2]))(bg(t))
    b=B(0.)
    while t<Tm and m>50:
        K=np.zeros((4,2,N));bs=(b,B(t+dt/2),None,B(t+dt));bs=(bs[0],bs[1],bs[1],bs[3])
        for q in range(4):
            f=0 if q==0 else (dt if q==3 else dt/2);S=s[:m]+f*K[q-1,0,:m];D=d[:m]+f*K[q-1,1,:m];S=np.minimum(S,S0*1.02);r=rhs(S,D,*bs[q],S0,al,K[q],m)
            if r<m: return 'trapped',t,S[r],hist
        ds=dt/6*(K[0]+2*K[1]+2*K[2]+K[3]);s=s+ds[0];d=d+ds[1];t+=dt;b=bs[3]
        m=int(np.searchsorted(s[:m],S0))
        if abs(t/H-round(t/H))<dt/2/H: hist.append((t,np.interp(np.log(1e-4),np.log(s[:m]),d[:m]/s[:m]**al)))
    return 'none',t,abs(d[:m]).max(),hist
am=ac.mean()
for al,Tm in ((1.,40),(1.5,75),(1.8,75),(2.1,60),(2.5,60)):
    for eps in (1.,-1.):
        r=run(eps,al,Tm,S0*np.exp(-(1-am)*Tm-9));h=r[3];rate=np.log(abs(h[-1][1]/h[1][1]))/(h[-1][0]-h[1][0]) if len(h)>3 else np.nan
        print('N %d dt %g alpha %.1f eps %+.0f: expected rate %.4f, measured %.4f; %s at t=%.2f, sigma or max|delta| %.3g'%(N,dt,al,eps,am-al*(1-am),rate,*r[:3]),flush=True)
