"""psi = sqrt(rho) V, sqrt(rho)=g/(r|phi_u|). Claim: D psi_r - (gb'/2) psi_r = F psi, D=d_u-(gb/2)d_r, F=(D sg_r-(gb'/2)sg_r)/sg - g U/2, U=-r^2 (d_r at fixed phi)(B/r).
Energy of the vector tangent to the cone: E = int [ (gb - x gb(1)) psi_x^2/2 - F psi^2 ] dx. Units r_c=1. Usage: energy.py"""
from base import *
eps=1e-30
def hu(o,h): b,g,gb=o.geo(h); return 0.5*gb*(o.D@h)+0.5*o.x*(o.B@g)*b
def ddir(f,h,v): return f(h+1j*eps*v).imag/eps
def potF(o,h):
    x=o.x[1:]; Dm=o.D
    hut=hu(o,h); b,g,gb=o.geo(h); pr=b; pu=o.A@hut; gbr=Dm@gb
    lphi=lambda q:(np.log(o.geo(q)[1])-np.log((o.A@hu(o,q))**2+0j)/2)          # log(g/|phi_u|)
    L=(np.log(g)-np.log(abs(pu))); Lr=Dm@L; Lrr=Dm@Lr
    # u-derivative: phi_uu from directional derivative of hu
    huu=ddir(lambda q:hu(o,q),h,hut); puu=o.A@huu; gu=ddir(lambda q:o.geo(q)[1],h,hut); Lu=gu/g-puu/pu; Lru=Dm@Lu
    s=Lr[1:]-1/x; srr=(Lrr[1:]+1/x**2)+s**2; sru=Lru[1:]+Lu[1:]*s                # sg_r/sg, sg_rr/sg, sg_ru/sg
    Br=lambda q:(lambda b_,g_,gb_,p_:(-2*p_*b_+gb_*b_**2)/g_)(*o.geo(q),o.A@hu(o,q))
    B=Br(h+0j).real; Bu=ddir(Br,h,hut); U=-x**2*((Dm@B)[1:]/x-B[1:]/x**2-(pr/pu)[1:]*Bu[1:]/x)
    return sru-gb[1:]/2*srr-gbr[1:]/2*s-g[1:]*U/2,dict(g=g,gb=gb,pu=pu,gbr=gbr,U=U)
def psimat(o,h): W,R,pu,pux,g,gb=wmaps(o,h); J=o.A@np.diag(o.x**2); return (J@W)/abs(pu)[:,None]   # psi = gV/(x|phi_u|); A = (1/x)int
def Eform(o,h):                                  # matrix on dh nodal values, Gauss quadrature on a fine grid
    F,q=potF(o,h); y,wq=np.polynomial.legendre.leggauss(200); y=(y+1)/2; wq=wq/2
    Ev=o.ev(np.eye(o.N),y); Ps=psimat(o,h); a=0.5*(q['gb']-o.x*q['gb'][-1]); p=Ev@Ps; pr=Ev@(o.D@Ps)
    F2=np.concatenate([[0],F])*o.x**2; F2[0]=F2[1:4]@np.array([3,-3,1])          # x^2 F regular
    af=Ev@a; Ff=(Ev@F2)/y**2
    return p.T@(-(wq*Ff)[:,None]*p)+pr.T@((wq*af)[:,None]*pr),p,wq,F2
if __name__=='__main__':
    yy=np.array([.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,1.])
    for tag,Ts in zip(TAGS,((4.86,4.96,5.06,5.2,5.3),(4.3,4.42,4.6,4.75))):
        B,S=bgrun(tag,128,Tend=7.5)
        for T in Ts:
            K=kit(B,S,T,48); o,h=K['o'],K['h']; F,q=potF(o,h)
            f=np.cos(3*o.x+.4); hut=hu(o,h); _,_,KK=lin(o,h,f[:,None],(1,1,1)); fu=KK[:,0]+0.5*q['gb'][-1]*o.x*(o.D@f)   # at fixed r
            pl=lambda hh,ff:(lambda W_,g_,pu_:(o.A@(o.x**2*(W_)))/pu_)(*(lambda pu_,h_,f_:(pu_*(o.B@f_)-(o.D@pu_)*(o.A@f_),0,pu_))(o.A@hu(o,hh),hh,ff))
            psi=pl(h,f); pu_=pl(h+1j*eps*hut,f+1j*eps*fu).imag/eps; pr=o.D@psi
            lhs=(o.D@pu_)-q['gb']/2*(o.D@pr)-q['gbr']/2*pr; rhs=F*psi[1:]; res=abs(lhs[4:]-rhs[3:]).max()/abs(rhs[3:]).max()
            E,p,wq,F2=Eform(o,h); 
            for n in (12,20):
                Bs=np.polynomial.chebyshev.chebvander(2*o.x-1,n-1); U_,s,Vt=np.linalg.svd(p@Bs,full_matrices=False); Z=Bs@Vt[:-1].T/s[:-1]; G=Z.T@(p.T*wq@p)@Z; e=np.linalg.eigvals(np.linalg.solve(G,Z.T@E@Z)).real; e=np.sort(e)
                if n==20: print(tag[4:],'T %.2f residual of the psi equation %.1e'%(K['T'],res),'x^2F:',np.round(o.ev(F2,yy),2))
                print('   n',n,'E relative to int psi^2, lowest:',np.round(e[:5],2),'negative:',int((e<0).sum()),flush=True)
