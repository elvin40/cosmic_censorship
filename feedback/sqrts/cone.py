"""Fourth-order coefficient of 1-lambda at an INTERIOR label (Y,1), reduced to one cone (W4_PROOF.md Sec. 2-3 with sources cut at Y).
psi(gam,e,a,iD,mu): one-cone density; gam constant on cells e (e[0]=0, zero beyond e[-1]), D=e[iD]; exchange weight mu. All integrals exact up to Gauss rule in d."""
import numpy as np,jax,jax.numpy as jn
jax.config.update('jax_enable_x64',True)
gx,gw=np.polynomial.legendre.leggauss(8);gx=(gx+1)/2;gw=gw/2
def psi(gam,e,a,iD,mu,parts=False):
    l=jn.diff(e);c0=lambda q:jn.r_[0.,jn.cumsum(q)];E=jn.sum(gam**2*l);J0=c0(gam*l);G0=c0(gam**2*l)
    B0=c0(J0[:-1]*l+gam*l**2/2);N0=c0(J0[:-1]**2*l+J0[:-1]*gam*l**2+gam**2*l**3/3);S0=c0(gam**2*(e[1:]**3-e[:-1]**3)/3);S1=c0(gam**2*(e[1:]**2-e[:-1]**2)/2)
    s=l[:,None]*gx[None];w=l[:,None]*gw[None];q=gam[:,None];z=lambda x:x[:-1,None];d=z(e)+s
    J=z(J0)+q*s;B=z(B0)+z(J0)*s+q*s**2/2;N=z(N0)+z(J0)**2*s+z(J0)*q*s**2+q**2*s**3/3;G=z(G0)+q**2*s;s0=z(S0)+q**2*(d**3-z(e)**3)/3;s1=z(S1)+q**2*(d**2-z(e)**2)/2
    def den(d,J,B,N,G,s0,s1,q,ins):
        U=J/d;P=G-J*U;be=q-U;b=a+d;D=e[iD];eD=E-G0[iD];en=E-G
        I=P/d**2*(s0+2*a*s1+a*a*P-2*a*U*B-N+b*b*d*be**2)-E*en+mu*en**2
        O=P/d**2*(S0[iD]+2*a*S1[iD]+a*a*(E-eD)-a*a*U*U*D-2*a*U*B0[iD]-N0[iD]+b*b*D*be**2+(a+D)**2*eD)
        return jn.where(ins,I,O)-a*a*P**2/d**2/2
    ins=(jn.arange(len(l))<iD)[:,None]
    T=jn.sum(w*den(d,J,B,N,G,s0,s1,q,ins))
    # tail d in (R,inf), t=R/d in (0,1): only 'O' if iD<=n (D<=R)
    R=e[-1];d=R/gx;w=R/gx**2*gw;o=jn.ones_like(d);T=T+jn.sum(w*den(d,o*J0[-1],B0[-1]+J0[-1]*(d-R),N0[-1]+J0[-1]**2*(d-R),o*G0[-1],o*S0[-1],o*S1[-1],0*o,False))
    return (.5-mu)*a*E**2+T, E, jn.sum(gam**2*(e[1:]**2-e[:-1]**2)/2)
if __name__=='__main__':
    # check: int_1^A psi da (mu=0) against the series code s4 at the label (Y,1)
    import sys;sys.path.insert(0,'../review_four');import s4
    for nm,f,m1 in (('v^2',lambda v:v**2,lambda v:(1+v+v*v)/3),('v-v^2',lambda v:v-v*v,lambda v:(1+v)/2-(1+v+v*v)/3)):
        v,vp=s4.lin(1.,801);KK,SS,_,_=s4.run(v,vp,s4.ser(f(v),0*v,0*v),True)
        for Y in (.2,.5,.8):
            i=int(round(Y*400));k=KK[i,:,-1];A=1/(1-Y);n,wt=np.polynomial.legendre.leggauss(10);aa=1+(A-1)*(n+1)/2;W=0;K2=0
            for a,u in zip(aa,wt*(A-1)/2):
                D=A-a;e=np.r_[np.linspace(0,1,41)*D,D+a*(np.geomspace(1,2000,161)-1)[1:]*1.];x=a+(e[1:]+e[:-1])/2
                xx=a+e;V=1-1/x;g=(f(V)-m1(V))/x
                p=psi(jn.array(g),jn.array(e),a,40,0.);W+=u*p[0];K2+=u*p[1]
            print(nm,Y,'K2',k[1],float(K2),'W4 series',k[2]-k[1]**2/2,'cone formula',float(W))
