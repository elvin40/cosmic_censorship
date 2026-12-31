from rcommon import *
import scipy.linalg as sl
from scipy.integrate import solve_ivp
sys.path.insert(0,H0+'/../cone_search')
if __name__=='__main__':
    B,S=bgrun(TAGS[0],128,Tend=6.7); T=4.86; K=spectral(B,S,T,64); o,h=K['o'],K['h']; ev=lambda v,z:o.ev(v,z); hu=hu_(o,h); pu=o.A@hu; _,g,gb=o.geo(h)
    X,x,Pr,lo=rays(K,B,1600); print('CLAIM 2 (own ray code, 1600 rays). phi_u(cone) at start %.3f; min|phi_u| on slice %.3f'%(pu[-1],abs(ev(pu,np.linspace(0,1,999))).min()))
    cum=lambda z,v:np.r_[z[0]*v[0],z[0]*v[0]+np.cumsum(np.diff(z)*(v[1:]+v[:-1])/2)]
    def V(z,f): Ph=cum(z,f); p,H=ev(pu,z),ev(hu,z); return (z*p*Ph-2*cum(z,H*Ph))/ev(g,z)
    def inv(z,gVp,gV):                       # dphi=pu*int (gV)'/(x^2 pu^2), Phi=x dphi
        p,H=ev(pu,z),ev(hu,z); w=gVp/z**2; I=cum(z,w/p**2); I[0]=0; q=(H-p); return p*I+z*(w/p)+q*I      # f=(x dphi)' = dphi + x dphi'
    w_,U=np.linalg.eig(K['P'].T); e=U[:,abs(w_).argmax()].real; W,R=np.linalg.eig(K['P']); r=R[:,abs(W).argmax()].real; e/=e@r; sgm=np.sign(V(np.linspace(.01,1,300),ev(r,np.linspace(.01,1,300)))[-1])
    # left functional on grid data by one application of P: coefficient of the mode in Pf
    lead=lambda f:(e@o.ev(np.eye(64),o.x)@np.interp(o.x,np.r_[0,x],np.r_[(Pr@f)[0],Pr@f]))*sgm
    for x0,s in ((.93,.04),(.93,.02),(.97,.015),(.98,.01)):
        b=np.exp(-((X-x0)/s)**2); G=ev(g,X); gV=G*b; f=inv(X,np.gradient(gV,X),gV); v=V(X,f); vi=V(x,Pr@f); i=vi.argmin(); print('  V bump at %.2f width %.3f: V before min %.4f max %.3f; image min %.3f at x=%.3f, max %.4f'%(x0,s,v.min(),v.max(),vi[i],x[i],vi.max()))
    out=[]
    for x0 in np.arange(.1,1.0,.05): b=np.exp(-((X-x0)/.03)**2); gV=ev(g,X)*b; out.append((round(x0,2),round(float(lead(inv(X,np.gradient(gV,X),gV))),2)))
    print('  growing component of V bumps (both signs => no power of P maps {V>=0} into itself or its negative):',out)
    for nm,f,k in (("dh_r>=0",np.tanh((X-.93)/.02),1),("dh_r>=0 and dh_rr>=0",.02*np.logaddexp(0,(X-.93)/.02),2)):
        d=f.copy(); im=Pr@f; z=np.linspace(max(x[0],.02),1,400); a=[d]; c=[im]
        dv=[np.gradient(d,X)]; di=[np.gradient(im,x)]
        if k==2: dv.append(np.gradient(dv[0],X)); di.append(np.gradient(di[0],x))
        m=(x>.05)&(x<.985); print('  cone %s: data derivatives min %s; image derivatives min %s max %s'%(nm,[round(float(q[3:-3].min()),4) for q in dv],[round(float(q[m].min()),2) for q in di],[round(float(q[m].max()),2) for q in di]))
        fr=[(round(x0,2),round(float(e@np.tanh((o.x-x0)/.05) if k==1 else e@(.05*np.logaddexp(0,(o.x-x0)/.05))),3)*float(sgm)) for x0 in (.1,.3,.5,.7,.9)]; print('     growing component of members of the cone:',fr)
    print('CLAIM 3')
    from energy import Eform,potF,psimat
    from css576 import guess,newton
    rng=np.random.default_rng(0)
    for k2,rates in ((1/3,'0'),(.5761319757,'1'),(.6968790018,'1'),(.7655895725,'1'),(.8615061528,'2')):
        for N in (48,64):
            o=Ops(N); h,res,_=newton(o,guess(k2,o)); h=h-h[0]; k,a,Kg=lin(o,h,np.eye(N),(1,1,1)); Lg=Kg/(-a); E,p,wq,F2=Eform(o,h); E=(E+E.T)/2; Ps=psimat(o,h); kap=-a; F,q=potF(o,h); hu=hu_(o,h); pu=o.A@hu; al=.5*(q['gb']-o.x*q['gb'][-1])
            C=np.polynomial.chebyshev.chebvander(2*o.x-1,11)@rng.normal(size=(12,3)); err=[]
            for f in C.T: gg=Lg@f-f; L=2*f@E@gg; Rr=-kap*(Ps[-1]@gg)**2; err.append(abs(L-Rr)/abs(Rr))
            neg=[]
            for n in (12,16,22):
                Bs=np.polynomial.chebyshev.chebvander(2*o.x-1,n-1); s,Vt=np.linalg.svd(p@Bs,full_matrices=False)[1:]; Z=Bs@Vt[:-1].T/s[:-1]; e=np.linalg.eigvalsh(Z.T@E@Z); neg.append(int((e<-1e-9*abs(e).max()).sum()))
            # zero count of (al psi')'+F psi=0 from the center; tail in log(1-x)
            aI=lambda z:ev2(al,z); ev2=lambda v,z:float(o.ev(v,z)[0]); eps=.03
            sol=solve_ivp(lambda t,y:[y[1]/max(ev2(al,t),1e-300),-ev2(F2,t)/t**2*y[0]],[eps,1-1e-6],[eps**2,2*eps*ev2(al,eps)],rtol=1e-9,atol=1e-14,max_step=.02); y=sol.y; z=int((np.diff(np.sign(y[0]))!=0).sum()); tail=int(y[0][-1]*y[1][-1]<0)
            print('  k2 %.5f N %d Newton %.0e | identity rel err %.1e | min alpha %.1e, |phi_u| in %.2f..%.2f, zeros of phi_u %d | negative directions, degree 12 16 22: %s | zeros of the lambda=1 solution %d + tail %d | rates>1 (REVIEW_COUNTING): %s'%(k2,N,res,max(err),al[:-1].min(),abs(pu).min(),abs(pu).max(),(pu[1:]*pu[:-1]<0).sum(),neg,z,tail,rates),flush=True)
    print('threshold solution')
    for T in (4.86,4.95):
        K=spectral(B,S,T,64); o,h=K['o'],K['h']; E=Eform(o,h)[0]; E=(E+E.T)/2; Z=legendre(o.x,18); P0=Spec(K,18).P0; q0=-Z.T@E@Z; q1=-(P0@Z).T@E@(P0@Z); e=np.linalg.eigvalsh(q0)
        def v(t): w,V=np.linalg.eigh(q1-t*q0); return w[0],V[:,0]
        ts=np.geomspace(.01,9000,400); m=[(v(t)[0]/(t*abs(e).max()),t) for t in ts]; b=max(m); best=None
        for t in ts:
            f=v(t)[1]; a0,a1=f@q0@f,f@q1@f
            if a0>=0 and a1<0 and (best is None or a1/abs(q1).max()<best[0]): best=(a1/abs(q1).max(),t,a0)
        print('  T %.2f: E has %d negative directions modulo translation (degree<18); best margin %.3f at t %.1f; explicit f with E(f)<=0 and E(Pf)>0 found: %s'%(T,(e>0).sum(),*b,best))
    for T in (4.5,5.0,5.36,5.42,5.6): K=spectral(B,S,T,48,length=.01); o=K['o']; pu=o.A@hu_(o,K['h']); y=np.linspace(0,1,2000); q=o.ev(pu,y); i=np.where(q[1:]*q[:-1]<0)[0]; print('  T %.2f zeros of phi_u at x ='%T,np.round(y[i],3))
