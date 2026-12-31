"""Second reader's solver. Equations are derived here by sympy from the nonlinear double-null system
(r_uv, phi_uv, mu_v; Ric = 2 dphi dphi), variables y = dr/r, f = dphi, n = dmu, rate lam = sigma+1.
Nothing is imported from kss.py, fields.py or review_k. l = -log t is the independent variable."""
import sympy as sp, numpy as np, sys, json
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def derive():
    s,l,e,lam,k=sp.symbols('s l e lam k',real=True); q=1-k**2
    F=[sp.Function(n)(l) for n in 'LPMyfn']; L,Ph,M,y,f,n=F      # L = log R
    r=sp.exp(-s+L)*(1+e*sp.exp(lam*s)*y); phi=k*s+Ph+e*sp.exp(lam*s)*f; mu=M+e*sp.exp(lam*s)*n
    du=lambda g: sp.exp(s)*(sp.diff(g,s)-q*sp.diff(g,l))          # z d_z = -d_l
    dv=lambda g: sp.diff(g,l)*sp.exp(l+q*s)                       # z=-e^{-l}: d_z = e^{l} d_l
    ru,rv,pu,pv=du(r),dv(r),du(phi),dv(phi)
    eqs=[r*(1-mu)*du(rv)-mu*ru*rv, r*du(pv)+ru*pv+rv*pu, r*rv*dv(mu)-r**2*(1-mu)*pv**2+mu*rv**2,
         r*ru*du(mu)-r**2*(1-mu)*pu**2+mu*ru**2]                  # last: u-constraint
    S={}; names='L P M y f n'.split()
    def jet(x):
        for a,g in zip(names,F):
            for d in (2,1): x=x.subs(sp.Derivative(g,(l,d)) if d>1 else sp.Derivative(g,l),sp.Symbol(a+str(d)))
            x=x.subs(g,sp.Symbol(a+'0'))
        return x.subs({s:0,l:0})
    # exponent factors: every equation is homogeneous in e^s and e^l up to an overall factor, so s=l=0 loses nothing
    Y=sp.symbols
    B=[sp.simplify(jet(x.subs(e,0))) for x in eqs]; N=[sp.simplify(jet(sp.diff(x,e).subs(e,0))) for x in eqs]
    v={a+str(d):sp.Symbol(a+str(d)) for a in names for d in (0,1,2)}
    bs=sp.solve([B[0],B[1],B[2]],[v['L2'],v['P2'],v['M1']],dict=True)[0]
    N3=[x.subs(bs) for x in N]
    ls=sp.solve(N3[:3],[v['y2'],v['f2'],v['n1']],dict=True)[0]
    Con=N3[3].subs(ls).subs(v['L0'],0); BC=B[3].subs(bs).subs(v['L0'],0)   # homogeneous in R
    a0=[v[c] for c in ('L1','P0','P1','M0')]; a1=[v[c] for c in ('y0','y1','f0','f1','n0')]
    rhs=[bs[v['L2']],bs[v['P2']],bs[v['M1']],ls[v['y2']],ls[v['f2']],ls[v['n1']]]
    return [sp.lambdify([k,lam]+a0+a1,x,'numpy',cse=True) for x in (rhs,[Con,BC])],(rhs,BC,k,lam,v)
(RHS,CON),SYM=derive()
def run(K,lam,le=14.,x0=1e-4,method='DOP853',rtol=1e-12,atol=1e-14,dense=False):
    k=np.sqrt(K);q=1-K;ka=K/q;al=(lam-1)/q      # growth t^{e}, factor E = exp(al*l) removed when al>0 or not: always
    # center series, x = 1-e^{-l}; L' ~ 1/x ; background from  p=1/x-(2-K)/(2q), H=k x/(2q)+(4-3K)k x^2/(12 q^2)
    x=x0;l0=-np.log1p(-x);p=1/x-(2-K)/(2*q);H=k*x/(2*q)+k*(4-3*K)/(12*q*q)*x*x
    g=(k-q*p*H)**2/(1+q*p)-q*H*H*p; g=H*H/3 if x<1e-3 else g
    b0=[p,0.,H*p,g/(1+g),np.log(x)]      # L',Phi,Phi',mu,L   (H = Phi'/L')
    # regular branch y=y0+c x, f=f0+d x: c,d from the 1/x terms of the ODE, solved numerically
    def lin(y0,f0):
        def res(c,d):
            r=RHS(k,lam,b0[0],b0[1],b0[2],b0[3],y0+c*x,c*(1-x),f0+d*x,d*(1-x),0.); return np.array([r[3]+c*(1-x),r[4]+d*(1-x)])
        r0=res(0,0);A=np.c_[res(1,0)-r0,res(0,1)-r0];c,d=np.linalg.solve(A,-r0);return [y0+c*x,c*(1-x),f0+d*x,d*(1-x),0.]
    Y0=np.r_[b0,lin(1.,0.),lin(0.,1.)]
    def F(l,Y):
        o=np.empty(15);L1,P,P1,M=Y[:4]
        for j in (0,1):
            v=Y[5+5*j:10+5*j]*1.;R=RHS(k,lam,L1,P,P1,M,*v)
            o[5+5*j:10+5*j]=[v[1]-al*v[0],R[3]-al*v[1],v[3]-al*v[2],R[4]-al*v[3],R[5]-al*v[4]]
        o[:5]=[R[0],P1,R[1],R[2],L1];return o
    s=solve_ivp(F,[l0,le],Y0,method=method,rtol=rtol,atol=atol,dense_output=dense);assert s.success
    Y=s.y[:,-1];L1,P,P1,M=Y[:4];t=np.exp(-le);H=P1/L1;rho=-L1
    con=max(abs(CON(k,lam,L1,P,P1,M,*Y[5+5*j:10+5*j])[0])/np.abs(Y[5+5*j:10+5*j]).max() for j in (0,1))
    P0=P-rho*H                                  # Phi at the cone; shift to 0. (d Phi/dlog t = rho H)
    R=1/(1+(-rho));                              # R(t)=R(0)(1+rho): normalize R(0)=1
    lamb=-rho/t*(1)                              # lambda_0 up to O(t)
    a=1/(np.exp(Y[4])/R)                         # R'(center) with R(0)=1
    sig=lam-1;amp=[]
    for j in (0,1):
        y,y1,f,f1,n=Y[5+5*j:10+5*j]
        r=R*y;tr=R*(rho*y-y1);ff=f+(P-P0)*y;tf=-f1+rho*H*y-(P-P0)*y1
        W=R*ff;tW=R*(rho*ff+tf);m=R*(y*M+n)/2
        J=K*(2+K+sig)*r-2*(1+K)**2*m
        G=0. if sig>=-.5 else (K*(2+K+sig)*r+2*k*(1+K)*W)/(K-sig)
        b=(tr+rho*G if sig<-.5 else tr-rho*J/(1+sig))*t**(ka);gam=(q+sig)*(tW-tr/k)-rho*(-K*W-J/k)   # E divided out: t^{-e1}=t^{ka}t^{al}. Both b forms have equal limits; G has a pole at sigma=K
        amp.append((b,gam,W,r))
    (b1,g1,*_),(b2,g2,W2,_)=amp
    c=((1/k-H)-((1/K+1)/(1-ka))/k*lamb*t)*lamb/(1+ka)*t**(-ka)
    # columns start with y=1 (r = a x) or f=1: divide by a^2 to compare with Section 4.4
    return dict(D=b1*g2-b2*g1,lam0=lamb,c=c,a=a,con=con,b=(b1,b2),g=(g1,g2),E=np.exp(al*le),sol=s.sol,Wr=np.array([x[2:] for x in amp]))
def root(K,**kw):
    return brentq(lambda la:run(K,la,**kw)['D'],1.5*K,2.6*K,xtol=1e-13,rtol=1e-12)
if __name__=='__main__':
    A=dict(method='DOP853',rtol=1e-12,atol=1e-14,le=14.,x0=1e-4)
    B=dict(method='LSODA',rtol=1e-10,atol=1e-13,le=12.,x0=3e-4)
    scan={}
    import csv
    for r in csv.DictReader(open('../scan.csv')): scan[round(float(r['k2']),6)]=float(r['sigma_star'])+1
    print('K | rate DOP853 | rate LSODA | rate/K | scan.csv | sign D at 1.5K,2.6K (DOP853) (LSODA) | D(lam=0) num, formula | D(lam=20) | constraint | c')
    for K in (.001,.003,.01,.03,.06,.1,.15,.2,.25,.3,.32,.33,.333):
        a=root(K,**A);b=root(K,**B)
        sg=[int(np.sign(run(K,f*K,**o)['D'])) for o in (A,B) for f in (1.5,2.6)]
        r0=run(K,0.,**A);form=-2*K**1.5*(1+K/(1-K))*r0['lam0']*r0['c'];hi=run(K,20.,**A)
        print(f"{K} | {a:.10f} | {b:.10f} | {a/K:.6f} | {scan.get(K,float('nan')):.10f} | {sg} | {r0['D']:.5e} {form:.5e} | {hi['D']:.4g} | {run(K,a,**A)['con']:.1e} | {r0['c']:.5g}",flush=True)
