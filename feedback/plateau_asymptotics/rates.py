"""Rate expansion. mu=lambda_1 H. In the frozen core frame d log(amplitude)/dt = lam (Lam+1)-1, Lam = lam_e(g) - a kappa^2 lam''/2, a = Airy number: Dirichlet 2.338; Robin from the scattering length delta(g): kappa Ai'(-a)/Ai(-a) = -1/delta.
Plateau part: from tau_a (intrinsic time SA after k0) to tau_e=-2; window part: the same formulas are not valid there; its factor is computed from the flow of the window of fixed length (passage constant).
usage: rates.py names"""
from pa_forms import *; from scatter import threshold; from scipy.optimize import brentq; from scipy.interpolate import interp1d
GG=np.arange(.16,.66,.02); IDEL=interp1d(GG,[1/threshold(g)[1] for g in GG],kind='cubic',fill_value='extrapolate')     # 1/delta is smooth through the resonance
def robin(kp,idel): return brentq(lambda a:kp*Airy(-a)[1]+idel*Airy(-a)[0],.3,2.33) if idel<0 else brentq(lambda a:kp*Airy(-a)[1]+idel*Airy(-a)[0],-4,1.1)
if __name__=='__main__':
    for g,gp in ((.5,-.04),(.4,-.04),(.4,-.01),(.3,-.04),(.2,-.03)):
        l2=6*(g/3)**1.5; kp=airy(g,gp)[1]; a=robin(kp,float(IDEL(g))); print('g %.2f gp %.3f kappa %.3f a_Robin %.4f: lam_e %.4f Dirichlet %.4f Robin %.4f'%(g,gp,kp,a,lame(g),lame(g)-2.338107*kp**2*l2/2,lame(g)-a*kp**2*l2/2))
    Lc=Loc(); SA=.8; L2=np.log(2+3**.5)
    for nm in sys.argv[1:]:
        h=Hp(nm,K); F=Forms(h,Lc); s=F.s; b=h.b; vp,Bp,lg=periodic(h); ka=s.k0+int(np.searchsorted(s.S,SA)); om=.5*np.log1p(Lc.X**2); o={k:F.at(k) for k in range(ka,s.k1+1)}
        am=lambda k,v:Bp[k]@v/(Bp[k]@o[k]['R1'])
        for ke in (int(np.argmin(abs(h.tau+2))),s.k1):
            r=np.arange(ka,ke+1)-s.k0; t=h.tau[ka:ke+1]; lam=s.lam[r]; g=s.g[r]; q=vp[ka].copy(); lgp=0.
            for k in range(ka,ke): q=h.S[k]@q; c=abs(q).max(); q/=c; lgp+=np.log(c)
            true=lgp+np.log(abs(am(ke,q)/am(ka,vp[ka]))); l2=6*(g/3)**1.5; kp=airy(g,F.gp[r])[1]; e=kp**2*l2/2; aR=np.array([robin(x,float(IDEL(y))) for x,y in zip(kp,g)]); I=lambda La:np.trapezoid(lam*(La+1)-1,t); full=np.array([o[k]['Lam'] for k in range(ka,ke+1)])
            # first-order amplitude term: d log a/ds = Lam + <L,(gp z_e' omega S_R - d_s S_R)>/<L,S_R>
            geo=0.
            for k in range(ka,ke):
                i=k-s.k0; L=(o[k]['Lraw']+o[k+1]['Lraw'])/2; R=(o[k]['Rraw']+o[k+1]['Rraw'])/2; geo+=(-(L@(o[k+1]['Rraw']-o[k]['Rraw']))+(-.5*np.sqrt(3))*(F.gL[i]+F.gL[i+1])/2*((s.g[i]+s.g[i+1])/2)**-1.5*(s.S[i+1]-s.S[i])*(L@(om*R)))/(L@R)
            If=I(full); H=b.H; C=lg-true
            print('%s H %.3f lambda_1 %.4f mu %.3f | plateau part tau %.2f..%.2f (front at X=%.1f): flow %.3f ; edge %.3f, Dirichlet %.3f, Robin %.3f, local operator %.3f, with first-order amplitude term %.3f | remaining window factor %.3f'%(nm,H,lg/H,lg,t[0],t[-1],zero(b,h.F[ke])/h.F[ke]['rc'],true,I(lame(g)),I(lame(g)-2.338107*e),I(lame(g)-aR*e),If,If+geo,C),flush=True)
