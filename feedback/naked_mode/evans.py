"""Connection coefficient gamma(lambda;K) for spherical perturbations of the self-similar interior.
Equations: COUNTING.md 2.6, 2.7. t=exp(-l), t=1 center, t=0 past cone. numpy only.
g(t) = gamma(lam)*[t^(-nu/2q)+...] + beta*[t^(+nu/2q)+...], nu=lam-1; gamma=0 <=> mode without rough part.
Cone expansions are double series in t^i s^j, s=t^kappa; c is the coefficient of (lam0 t)^kappa in w."""
import numpy as np, sys
def params(K): q=1-K; return q,K/q
def center(K,n=30):
    q,ka=params(K); w=np.zeros(n); P=np.zeros(n); P[1]=1.
    def mul(a,b): return np.convolve(a,b)[:n]
    for i in range(1,n-1):
        one=np.zeros(n); one[0]=1
        F=w/1
        # P_l = P + 1+2w+w^2/K ;  P w_l = ka(1-w)P + w(w^2/K+2w-1)
        rhsP=P+one+2*w+mul(w,w)/K
        P[i+1]=rhsP[i]/(i+1)
        R=ka*mul(one-w,P)+mul(w,mul(w,w)/K+2*w-one)
        # coefficient at order i: sum P_j (i-j+1) w_{i-j+1} ; j=1 gives i*w_i ; R contains -w_i
        s=sum(P[j]*(i-j+1)*w[i-j+1] for j in range(2,i+1))
        w[i]=(R[i]+w[i]-s)/(i+1)
    return w,P
def rhs(y,K,mu):
    q,ka=params(K); w,P=y[0],y[1]; p=1/P; g=y[2]; h=y[3]
    wl=ka*(1-w)+p*w*(w*w/K+2*w-1); Pl=P+1+2*w+w*w/K; pl=-p*p*Pl
    S=w*(1+2*q*p)-K; Sl=wl*(1+2*q*p)+2*q*w*pl
    a=p+Sl/S-wl/(w+K)
    # g_ll + 2a g_l = a g/q + mu^2 g
    return np.array([wl,Pl,h,(a/q+mu*mu)*g-2*a*h])
def interior(K,lams,l1,N=6000):
    """integrate from the center to l1; returns w,p at l1 and g, dg/dl for each lam"""
    q,ka=params(K); mu=(np.asarray(lams,float)-1)/(2*q); m=len(mu)
    wc,Pc=center(K); l0=2e-3; pv=lambda c:np.polyval(c[::-1],l0)
    # g = 1 + l/(2q) + g2 l^2, g2 from a = 2/l + a0: fitted from the same formula
    f=lambda l:(np.polyval(wc[::-1],l),np.polyval(Pc[::-1],l))
    def a_of(l):
        w,P=f(l);p=1/P;wl=ka*(1-w)+p*w*(w*w/K+2*w-1);pl=-p*p*(P+1+2*w+w*w/K);S=w*(1+2*q*p)-K
        return p+(wl*(1+2*q*p)+2*q*w*pl)/S-wl/(w+K)
    a0=(4*(a_of(5e-3)-2/5e-3)-(a_of(1e-2)-2/1e-2))/3  # O(l^2)
    a0=2*(a_of(5e-3)-2/5e-3)-(a_of(1e-2)-2/1e-2)
    g1=1/(2*q); g2=(a0/q+mu*mu+2*g1/q-2*a0*g1)/10
    y=np.array([np.full(m,pv(wc)),np.full(m,pv(Pc)),1+g1*l0+g2*l0**2,g1+2*g2*l0])
    # graded steps: l=exp(x)
    xs=np.linspace(np.log(l0),np.log(l1),N+1); F=lambda x,y:np.exp(x)*rhs(y,K,mu)
    for i in range(N):
        x=xs[i];d=xs[i+1]-x
        k1=F(x,y);k2=F(x+d/2,y+d/2*k1);k3=F(x+d/2,y+d/2*k2);k4=F(x+d,y+d*k3); y=y+d/6*(k1+2*k2+2*k3+k4)
    return y[0,0],1/y[1,0],y[2],y[3]
class Ser:
    def __init__(s,K,M=22.):
        s.K=K;s.q,s.ka=params(K);s.I=int(M)+1;s.J=int(M/s.ka)+1
        i,j=np.meshgrid(np.arange(s.I),np.arange(s.J),indexing='ij'); s.m=i+s.ka*j; s.mask=s.m<=M
    def mul(s,a,b):
        n=(2*s.I,2*s.J); r=np.fft.irfft2(np.fft.rfft2(a,n)*np.fft.rfft2(b,n),n)[:s.I,:s.J]; return r*s.mask
    def conv(s,a,b):  # exact order convolution (no FFT noise)
        r=np.zeros((s.I,s.J))
        for i in range(s.I):
            for j in range(s.J):
                if a[i,j]!=0: r[i:,j:]+=a[i,j]*b[:s.I-i,:s.J-j]
        return r*s.mask
    def bg(s,c):
        """series in tau=lam0*t: p = tau+..., w = 1 + ... + c tau^kappa + ..."""
        K,ka=s.K,s.ka; Z=lambda:np.zeros((s.I,s.J)); p=Z();W=Z();p[1,0]=1;W[0,1]=c; o=Z();o[0,0]=1
        dp=s.m-1; dW=s.m-ka; dp[1,0]=1;dW[0,1]=1; dp=np.where(abs(dp)<1e-11,np.inf,dp); dW=np.where(abs(dW)<1e-11,np.inf,dW)
        for _ in range(200):
            w=o+W; w2=s.conv(w,w)/K
            rp=s.conv(s.conv(p,p),o+2*w+w2); rW=-s.conv(s.conv(p,w),w2+2*w-o)
            pn=rp/dp;pn[1,0]=1;Wn=rW/dW;Wn[0,1]=c
            e=abs(pn-p).max()+abs(Wn-W).max();p,W=pn,Wn
            if e==0:break
        s.p,s.w=p,o+W
        S=s.conv(s.w,o+2*s.q*p)-K*o; D=lambda f:s.m*f
        # a = D log G = -p + DS/S - Dw/(w+K)
        def div(n,d):
            r=Z();d0=d[0,0];e=d.copy();e[0,0]=0
            for _ in range(200):
                rn=(n-s.conv(e,r))/d0
                if abs(rn-r).max()==0:break
                r=rn
            return r
        s.a=-p+div(D(S),S)-div(D(s.w),s.w+K*o)
    def ev(s,f,tau): return float(np.sum(f*tau**s.m*s.mask))
    def frob(s,mu,tau):
        """solution tau^mu(1+...): (x^2-mu^2) g_m = -[2a Dg + a g/q]_m, x=m+mu; value and D-derivative (D=t d/dt)"""
        g=np.zeros((s.I,s.J));g[0,0]=1;x=s.m+mu;den=s.m*(s.m+2*mu);den[0,0]=1
        den=np.where((abs(den)<1e-11)|~s.mask,np.inf,den)  # c=0: numerator vanishes too; c!=0: a pole of gamma, do not call there
        for _ in range(200):
            r=-(2*s.conv(s.a,x*g)+s.conv(s.a,g)/s.q)/den;r[0,0]=1
            if abs(r-g).max()<=1e-300:break
            g=r
        T=tau**x*s.mask
        return float((g*T).sum()),float((g*x*T).sum())
def match(K,w1,p1,M=22.,cfix=None):
    """find c and tau at the matching point"""
    s=Ser(K,M); c=0. if cfix is None else cfix; tau=p1/(1+3*p1) if cfix is None else p1
    def F(c,tau): s.bg(c); return np.array([s.ev(s.w,tau)-w1,s.ev(s.p,tau)-p1])
    if cfix is not None:
        s.bg(c)
        for _ in range(60):
            f=s.ev(s.p,tau)-p1; d=float(np.sum(s.p*s.m*np.where(s.mask,tau**(s.m-1),0))); tau-=f/d
            if abs(f)<1e-17:break
        return s,c,tau,s.ev(s.w,tau)-w1
    c=(w1-1)/tau**s.ka
    for _ in range(40):
        f=F(c,tau);h=1e-6;J=np.c_[(F(c+h,tau)-F(c-h,tau))/(2*h),(F(c,tau*(1+h))-F(c,tau*(1-h)))/(2*h*tau)]
        d=np.linalg.solve(J,f);c-=d[0];tau-=d[1]
        if abs(d).max()<1e-14*(1+abs(c)):break
    F(c,tau); return s,c,tau,np.abs(F(c,tau)).max()
def gamma(K,lams,l1=5.,M=22.,N=6000,smooth=False):
    """gamma normalized with g(center)=1 and e^{nu xi}=t^{-nu/2q}"""
    w1,p1,g,gl=interior(K,lams,l1,N); s,c,tau,res=match(K,w1,p1,M,0. if smooth else None)
    lam0=tau/np.exp(-l1); out=[]
    for i,L in enumerate(lams):
        mu=(L-1)/(2*s.q)      # wanted: coefficient of t^{-mu}
        A,DA=s.frob(-mu,tau);B,DB=s.frob(mu,tau); Dg=-gl[i]
        out.append((g[i]*DB-Dg*B)/(A*DB-DA*B)*lam0**(-mu))
    return np.array(out),c,lam0,res
if __name__=='__main__':
    # check 1: K=1/3, closed form up to an elementary factor; compare zeros and the finite part 2.356312 at 0
    for l1,N in ((4.,4000),(5.,8000)):
        G,c,l0,res=gamma(1/3,[1e-4,-1e-4,.5,1.5],l1,N=N,smooth=True)
        print('K=1/3 gamma_prime(0)=',(G[0]-G[1])/2e-4,'(finite part in finite_part.log: 2.356312) mismatch',res,'gamma(.5,1.5)',G[2:])
