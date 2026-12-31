"""Exterior evolution in t (needed where w>=1 stops the march in s): theta_t+(1-w)theta_s=w(a theta+zeta), given periodic cone data, smooth initial theta. Reports trapping inside the region of rays that start at s<1e-3 (independent of the initial transient)."""
from phase import *
import numba as nb
@nb.njit(cache=True)
def fields(th,mu0,z0,ds):
    n=len(th); mu=np.empty(n); z=np.empty(n); lw=np.empty(n); mu[0]=mu0;z[0]=z0;lw[0]=0.;a0=mu0/(1-mu0)
    for i in range(1,n):
        q=1+.5*(th[i]**2+th[i-1]**2); f=1-1/q; mu[i]=f+(mu[i-1]-f)*np.exp(-q*ds); 
        if mu[i]>.9995: return mu,z,lw,i
        a1=mu[i]/(1-mu[i]); am=.5*(a0+a1); e=np.exp(-am*ds); z[i]=z[i-1]*e-.5*ds*(th[i-1]*e+th[i]); lw[i]=lw[i-1]+(am-1)*ds; a0=a1
    return mu,z,lw,n
@nb.njit(cache=True)
def sl(th,x,ds):                                      # cubic interpolation at x
    n=len(th); o=np.empty(len(x))
    for j in range(len(x)):
        y=min(max(x[j]/ds,0.),n-1.); i=min(max(int(y),1),n-3); f=y-i; o[j]=-f*(f-1)*(f-2)/6*th[i-1]+(f+1)*(f-1)*(f-2)/2*th[i]-(f+1)*f*(f-2)/2*th[i+1]+(f+1)*f*(f-1)/6*th[i+2]
    return o
def tev(k,A,P,ds=.01,dt=.01,S=14.,per=12,ell=.3,x0=1e-3):
    c=Cone(-k+A*2**.5*np.cos(2*np.pi*grid(128,P)/P),P); n=int(round(P/dt)); dt=P/n; F=np.fft.fft; tt=np.arange(n+1)*dt; I=lambda g:np.real(np.exp(tt[:,None]*c.k)@(F(g)))/128
    M=I(1-c.N);Z=I(c.ze);H=I(c.th); s=np.arange(int(S/ds)+1)*ds; th=H[0]*np.exp(-s/ell); ray=x0; mm=0.
    def rh(th,j): mu,z,lw,m=fields(th,M[j],Z[j],ds); w=np.exp(np.minimum(lw,50.)); return mu,w,w*(mu/(1-mu)*th+z),m
    for q in range(per*n):
        j=q%n; mu,w,f,m=rh(th,j)
        if m<len(s): return ('trapped core' if s[m]<ray else 'trapped transient'),q*dt/P,s[m],ray,mm
        i=np.searchsorted(s,ray); mm=max(mm,mu[:i+1].max()) if ray>1 else mm
        xp=s-dt*(1-w); p=sl(th+dt*f,xp,ds); p[0]=H[j+1]; mu,w1,f1,m=rh(p,j+1)     # Heun, semi-Lagrangian
        if m<len(s): return ('trapped core' if s[m]<ray else 'trapped transient'),q*dt/P,s[m],ray,mm
        v=.5*((1-w1)+np.interp(xp,s,1-w)); xp=s-dt*v; th=sl(th+.5*dt*f,xp,ds)+.5*dt*f1; th[0]=H[j+1]; ray=min(ray+dt*(1-np.interp(ray,s,w)),S-1)
    return 'naked',per,0,ray,mm
def J(q): return q,tev(*q[0],**q[1])
if __name__=='__main__':
    L=[((k,A,P),kw) for A,P,ks in ((.2,P0,(.041,.0415,.0425,.043)),(.4,P0,(.21,.214,.218,.222,.23,.25,.28)),(.5,P0,(.29,.31,.33,.35,.4,.45,.5)),(.5,P0/2,(.44,.46,.48,.5,.55,.6)),(.3,P0/2,(.10,.102,.105,.11)),(.6,P0/2,(.24,.28,.35,.45))) for k in ks for kw in ({},dict(ds=.005,dt=.005),dict(ell=.1))]
    with Pool(12) as p:
        for q,r in p.imap(J,L): print('k %.4f A %.2f P/P0 %.2f k/<z2> %.4f'%(q[0][0],q[0][1],q[0][2]/P0,q[0][0]/(q[0][0]**2+q[0][1]**2)),q[1],r[0],np.round(np.array(r[1:],float),3),flush=True)
