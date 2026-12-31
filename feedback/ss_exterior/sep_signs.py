"""Orbit from C to S- (the only untrapped-in-between exterior): signs of (-1)^i d^i/ds^i of B, C, D, 1/P. Integrated backward from S- along its stable direction.
Prediction: all >=0 for every order (Section 3.2), and D ~ analytic + c s^kap with sign c = (-1)^(n+1), n=floor(kap)."""
from mpmath import mp, mpf, sqrt, exp, binomial, factorial
from smooth_ext import step, series
mp.dps=45
for kap in ('0.7','1.35922','1.8','2.29901','3.266','5.231','7.2126','14.186'):
    kap=mpf(kap);K=kap/(1+kap);k=sqrt(K);q=1-K;be=k/(1+k);r0=1/(2*(1+k))
    lam=(k/q-sqrt(K/q**2+4/q))/2                       # stable eigenvalue
    e=mpf(10)**-18; dH=e; dr=dH/(2*(1+k)*(-1-lam))     # H>1, rho<rho*
    r=r0+dr; x=r*(1+dH); h=mpf('-0.04'); R2=mpf(1); L=mpf(0); orb=[]
    # carry log r by summing rho: use Simpson on step halves
    lr=mpf(0)
    while r>mpf('1e-5'):
        # Gauss-free: integrate rho exactly by Taylor step of (rho,X) with mid values (Boole)
        v=[r]+[step(r,x,k,q,h*j/8,28)[0] for j in range(1,9)]
        w=[989,5888,-928,10496,-4540,10496,-928,5888,989]
        lr+=h*sum(a*b for a,b in zip(w,v))/28350
        r,x=step(r,x,k,q,h,28); L+=h; orb.append((L,r,x,lr))
    # normalize P(0)=1, rho~s/2*B0; s=e^{L-L0}
    lr0=orb[-1][3]-orb[-1][1]; L0=orb[-1][0]-mp.log(orb[-1][1])
    imax=int(kap)+3; ok=True; mn=mpf(10)
    for (L,r,x,lr) in orb[::40]:
        s=exp(L-L0); P=exp(2*(lr-lr0)); N=imax+1
        # Taylor coefficients at s from the closed system
        a=[2*x*P/s-2*r*P/s]; b=[2*r*P/s]; sB=2*r*P/s
        c=[be*b[0]+ (1-2*k*0)*0]                       # placeholder, set below
        T=(k*b[0]**2+(1+k)*b[0]*a[0]+a[0]**2/2)/P; c[0]=be*b[0]-s*T
        p=[P]; V=[1/P]
        conv=lambda u,v,n:sum(u[i]*v[n-i] for i in range(n+1))
        for n in range(N):
            p.append(b[n]/(n+1)); 
            q2=[k*conv(b,c,i)+k*conv(c,a,i)+(1+k)*(1+kap)*conv(b,a,i)+((be+1)/2+kap)*conv(a,a,i) for i in range(n+1)]
            cn=-conv(V,q2,n)/(n+1)
            bn=(c[n]-be*b[n]-n*b[n])/((n+1)*s); an=(kap*a[n]-c[n]-n*a[n])/((n+1)*s)
            V.append(-sum(p[i]*V[n+1-i] for i in range(1,n+2))/P); c.append(cn);b.append(bn);a.append(an)
        for u in (a,b,c,V):
            for i in range(imax+1):
                val=(-1)**i*u[i]*s**i/abs(u[0]); mn=min(mn,val); ok&=val>0
    # coefficient c: compare w on the orbit with the analytic curve at small rho
    ww=series(K,28); L,r,x,lr=[o for o in orb if o[1]<mpf('0.01')][0]
    c0=(k*x/r-mp.polyval(ww[::-1],r))/r**kap
    print('kap %.5f n=%d orders<=%d all signs positive: %s (min scaled %.2e)  coefficient c %.5g, sign*(-1)^(n+1) = %+d'%(kap,int(kap),imax,ok,mn,c0,int(mp.sign(c0))*(-1)**(int(kap)+1)),flush=True)
