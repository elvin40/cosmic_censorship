"""gamma(i w;K) on the imaginary axis for the self-similar interiors, and the zero count by the argument principle.
Same equations as ../naked_mode/evans.py; complex lambda. Fredholm-type count: zeros - poles of gamma in Re lam>0 = winding along the axis."""
import sys; sys.path.insert(0,'../naked_mode'); sys.dont_write_bytecode=True
import numpy as np, evans as E
def interior(K,lams,l1,N=3000):
    q,ka=E.params(K); mu=(np.asarray(lams,complex)-1)/(2*q); m=len(mu); wc,Pc=E.center(K); l0=2e-3; pv=lambda c,l:np.polyval(c[::-1],l)
    def a_of(l):
        w,P=pv(wc,l),pv(Pc,l);p=1/P;wl=ka*(1-w)+p*w*(w*w/K+2*w-1);pl=-p*p*(P+1+2*w+w*w/K);S=w*(1+2*q*p)-K; return p+(wl*(1+2*q*p)+2*q*w*pl)/S-wl/(w+K)
    a0=2*(a_of(5e-3)-2/5e-3)-(a_of(1e-2)-2/1e-2); g1=1/(2*q); g2=(a0/q+mu*mu+2*g1/q-2*a0*g1)/10
    y=np.array([np.full(m,pv(wc,l0)),np.full(m,pv(Pc,l0)),1+g1*l0+g2*l0**2,g1+2*g2*l0],complex); xs=np.linspace(np.log(l0),np.log(l1),N+1); F=lambda x,y:np.exp(x)*E.rhs(y,K,mu)
    for i in range(N):
        x=xs[i];d=xs[i+1]-x; k1=F(x,y);k2=F(x+d/2,y+d/2*k1);k3=F(x+d/2,y+d/2*k2);k4=F(x+d,y+d*k3); y=y+d/6*(k1+2*k2+2*k3+k4)
    return y[0,0].real,(1/y[1,0]).real,y[2],y[3]
def frob(s,mu,tau):
    g=np.zeros((s.I,s.J),complex);g[0,0]=1;x=s.m+mu;den=s.m*(s.m+2*mu);den[0,0]=1;den=np.where((abs(den)<1e-11)|~s.mask,np.inf,den)
    for _ in range(200):
        r=-(2*s.conv(s.a,x*g)+s.conv(s.a,g)/s.q)/den;r[0,0]=1
        if abs(r-g).max()<=1e-13*abs(g).max():break
        g=r
    T=tau**x*s.mask; return (g*T).sum(),(g*x*T).sum()
def conv(s,a,b):
    r=np.zeros((s.I,s.J),complex)
    for i in range(s.I):
        for j in range(s.J):
            if a[i,j]!=0: r[i:,j:]+=a[i,j]*b[:s.I-i,:s.J-j]
    r=r*s.mask; return r if np.iscomplexobj(a) or np.iscomplexobj(b) else r.real
E.Ser.conv=conv
def gamma(K,lams,l1=5.,M=14.,smooth=False):
    w1,p1,g,gl=interior(K,lams,l1); s,c,tau,res=E.match(K,w1,p1,M,0. if smooth else None); lam0=tau/np.exp(-l1); o=[]
    for i,L in enumerate(lams):
        mu=(L-1)/(2*s.q); A,DA=frob(s,-mu,tau);B,DB=frob(s,mu,tau); o.append((g[i]*DB+gl[i]*B)/(A*DB-DA*B)*lam0**(-mu))
    return np.array(o),c
if __name__=='__main__':
    # control: closed form at K=1/3 (NAKED_MODE.md 3.4) needs a complex Gamma function
    from scipy.special import gamma as Ga
    z=np.array([.3j,1j,3j]); G,_=gamma(1/3,z,smooth=True); C=8*np.pi**.5*2**(-1.5*z)*Ga(1.5*z-1.5)/z/Ga(.75*z)**2; print('control K=1/3 ratio-1',abs(G/C-1),flush=True)
    w=np.r_[np.geomspace(1e-3,.1,8),np.linspace(.15,6,60)]
    for K in list(np.arange(.06,.9,.04).round(4))+[1/3+.002,.5761319757+.002,.5761319757-.002,.655,.66,.675,.745,.755]:
        q,ka=E.params(K)
        if abs(ka-round(ka))<.02: continue
        G,c=gamma(K,1j*w); ph=np.unwrap(np.angle(G)); d=abs(np.diff(ph)).max()
        # count: large-w phase of gamma against lam: normalise with K=1/3 closed form (0 zeros; poles 1, 1/3 [i=1 pole at 1-q], total from formula)
        G0=8*np.pi**.5*2**(-1.5j*w)*Ga(1.5j*w-1.5)/(1j*w)/Ga(.75j*w)**2
        m=abs(G/G0); print('K %.4f kappa %.3f c %+.3e min over w of |gamma| %.3e at w=%.3f; |gamma/gamma_1/3| min %.3e at %.3f; largest phase step %.2f; phase(end)-phase(0+) minus the same at 1/3: %.4f pi'%(K,ka,c,abs(G).min(),w[abs(G).argmin()],m.min(),w[m.argmin()],d,((ph[-1]-ph[0])-(np.unwrap(np.angle(G0))[-1]-np.unwrap(np.angle(G0))[0]))/np.pi),flush=True)
