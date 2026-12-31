"""Tests 3.2 and 3.3, and the quadratic part of 3.1 at small width. Usage: center2.py tag 96 N"""
from center import *
from scipy.optimize import brentq as br
def ext(T,r0,l,n,Tl):                              # exterior response of one bump: max over 1<r/rc<2 of |dtheta|/a at times T+k*HE.. (own domain, outer edge just outside the bump)
    C,h,R,u,Tb=state(B,S,T,n,r0+5*l); rc=R/(r0+5*l); D=bump(C.o.x*R,r0*rc,l*rc)[:,None]
    out=march(C,h,R,u,Tb+Tl,D=D,store=10,trim=True,lo=2.1,hi=4.)[1]; res=[]
    for s in out:
        t=Tof(s); y=np.linspace(1,2,200)*float(B.rc(t))/s[1]; ok=y<=1
        d=C.o.ev(C.o.x*(C.o.B@s[3][:,0]),y[ok]); f=C.o.ev(s[3][:,0],y[ok]); res.append((t-Tb,abs(d).max(),abs(f).max()))
    return np.array(res)
if __name__=='__main__':
    print('N',N,'## 3.2 scale invariance (the background field changes sign, so C must change sign): C for the same l/r_cone and r0/r_cone=.3 at injection time T and T+Delta/2 (direct runs)'); dv=[]
    for p in np.arange(0,1,.125):
        a=direct(T0+p*HE,[(.3,l) for l in (.05,.1,.2)],1.03,n=128)[0]; b=direct(T0+(p+1)*HE,[(.3,l) for l in (.05,.1,.2)],1.03,n=128)[0]; dv.append(abs(a+b)/abs(a).max()); print('   phase %.3f '%p,np.round(a,4),np.round(b,4))
    print('  largest difference relative to the largest C of the phase: %.3f, median %.4f'%(np.max(dv),np.median(dv)))
    print(' arrival phase scan: r0*a = (u*-u_arrival), l=s*(u*-u_arrival), injected 1.2 in T before arrival. C_arr: growing perturbation in max|dmu| units scaled to the arrival time')
    ss=(.05,.1,.2,.4); tab=[]
    for p in np.arange(0,1,1/12):
        Ta=T0+(p+1)*HE; Ti=Ta-1.2; i0=int(np.argmin(abs(Ts-Ti))); rc=float(B.rc(Ts[i0])); y0=br(lambda y:arrive(i0,y*rc)-Ta,.05,.75,xtol=1e-4); left=np.exp(-Ta); mu_c=mm[np.argmin(abs(Ts-Ta))]
        q=[Cadj(Ts[i0],y0,s*left/rc)*left/(y0*rc)*np.exp(LAM*(Ta-Ts[i0])) for s in ss]; tab.append([p,y0,mu_c,*q]); print('   arrival phase %.3f r0/rc %.3f max mu at arrival %.3f | '%(p,y0,mu_c),' '.join('s=%.2f: %7.3f'%z for z in zip(ss,q)))
    tab=np.array(tab); print('  most effective arrival phase per s:',[(s,round(float(tab[abs(tab[:,3+i]).argmax(),0]),3)) for i,s in enumerate(ss)],' correlation of |C_arr| with max mu:',[round(float(np.corrcoef(abs(tab[:,3+i]),tab[:,2])[0,1]),2) for i in range(4)],' max/min of |C_arr|:',[round(float(abs(tab[:,3+i]).max()/abs(tab[:,3+i]).min()),1) for i in range(4)])
    T=T0; g=.612; rho=np.exp(-g*HE); d0,l0=.45,.12
    print('## 3.3 trains: distance to the cone d_n=%.2f*rho^n, width l_n=%.2f*rho^n, amplitude q^n in dphi'%(d0,l0))
    for rr,nm in ((rho,'rho=exp(-0.612 Delta/2)=%.3f'%rho),(np.exp(-HE),'rho=exp(-Delta/2)=%.3f'%np.exp(-HE))):
        n=np.arange(6); ci=np.array([Cadj(T,1-d0*rr**k,l0*rr**k) for k in n]); print(' '+nm+' INSIDE: c_n (projection)',' '.join('%.2e'%x for x in ci),' ratios',np.round(ci[1:]/ci[:-1],4),' predicted |ratio| rho^((lam-1)/0.612) = %.4f'%rr**((LAM-1)/g))
        for q in (.5,1,5,17.8,40): cs=np.cumsum(ci*q**n); print('    q=%.1f: |sum of n bumps|/|largest single bump so far| '%q,np.round(abs(cs)/np.maximum.accumulate(abs(ci*q**n)),2),' |sum|/|c_0|',np.round(abs(cs/ci[0]),2))
    dc=[]
    for k in range(4): a=direct(T,[(1-d0*rho**k,l0*rho**k)],1.0,n=N)[0][0]; dc.append(a)
    print('  direct runs, single inside bumps n=0..3 (rho=%.3f):'%rho,' '.join('%.2e'%x for x in dc),' three bumps in one run q=5:',direct(T,[(1-d0,l0)],1.0,n=N,f=gau)[0][0]+0)
    C,h,R,u,Tb=state(B,S,T,N,1.0); D=sum(5.**k*bump(C.o.x*R,(1-d0*rho**k)*R,l0*rho**k*R) for k in range(4))[:,None]
    out=march(C,h,R,u,Tb+HE+2e-3,D=D,store=1,trim=False)[1]; o,R2,T2,qv,_=functional(T+HE); out=[s for s in out if -np.log(B.us-s[0])<T2+1e-3]; print('   train of 4 with q=5 in one direct run: %.4e, sum of singles %.4e'%((qv@last(out,T2,o.x*R2,C.o))[1]*np.exp(-LAM*(T2-Tb)),sum(5.**k*dc[k] for k in range(4))))
    # outside: compact bumps, d_n - l_n > 0
    k=np.arange(3); c=[direct(T,[(1+d0*rho**j,.9*d0*rho**j)],1+2*d0*rho**j,n=N,f=(cf,cd),lo=1.05+2*d0*rho**j,hi=9.)[0][0] for j in k]; print(' OUTSIDE, compact support l_n=0.9 d_n, direct C:',c,' (projection: exactly 0)')
    print(' OUTSIDE exterior response, Gaussian l_n=.12 rho^n: largest |dtheta| on 1<r/rc<2 after emission, per unit a, and the T at which it occurs'); E0=[]
    for j in range(4):
        r=ext(T,1+d0*rho**j,l0*rho**j,N,(j+1.3)*HE); i=r[:,1].argmax(); late=r[r[:,0]>(j+.0)*HE]; m=late[:,1].argmax(); E0.append(late[m,1]); print('    n=%d: overall max %.3f at dT %.2f; max after dT>%d half echoes %.4f at %.2f'%(j,r[i,1],r[i,0],j,late[m,1],late[m,0]))
    E0=np.array(E0); print('    response ratios',np.round(E0[1:]/E0[:-1],3),' predicted 1/rho^(1+0.388/0.612) = %.3f; so the exterior response of the train stays level at q = %.3f and falls for smaller q'%(rho**-(1+.388/.612),rho**(1+.388/.612)))
