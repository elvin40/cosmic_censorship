"""Cones {f: F_i f>=0 for all i}. Tests in an L2-orthonormal basis of dh = polynomials of degree<n (modulo translation when F vanishes on it):
r1 = max_i, med_i of NNLS residual |F_iP - sum_j M_ij F_j|/|F_iP|, M>=0  (0 iff invariant);  r2 same for P^2;
rinf = NNLS residual of the left leading vector e* on the F_j (if >0 no power of P maps the cone into itself). mode: is the growing mode in +-cone."""
from quadratic import *
from scipy.optimize import nnls
from energy import hu,ddir
def nr(R,F):
    Fn=F/np.linalg.norm(F,axis=1)[:,None]; return np.array([nnls(Fn.T,r/np.linalg.norm(r),maxiter=20000)[1] for r in R])
def fams(K,o,h,B,S,M):
    x=o.x; b,g,gb=o.geo(h); W=K['W']; pu=K['pu']; D=o.D; I=np.eye(M); y=np.r_[np.linspace(.02,.98,49),.99,1.]; Ev=o.ev(I,y); A2=np.diag(x**2); xi=lambda p:(y**-p)[:,None]
    gV=np.diag(x**3)@(np.linalg.solve(np.diag(np.where(x>0,x**2,1)),o.A@A2@W)); V3=np.where(x>0,1,0)[:,None]*(o.A@A2@W); q3=(Ev@V3)*xi(2)                 # gV/x^3
    Vv=gV/g[:,None]; f,n=pert(o,h,1.,I); m=(1-gb/g)
    lnh=lin(o,h,I,(1,1,1))[2]; hut=hu(o,h); fu=lnh+0.5*gb[-1]*x[:,None]*D       # d_u of dh at fixed r
    ge=lambda hh,dd:(lambda W_: (x[:,None]*(o.A@A2@W_)))(((o.A@hu(o,hh))[:,None]*o.B-(D@(o.A@hu(o,hh)))[:,None]*o.A)@dd)
    gVu=ge(h+1j*eps*hut,I+1j*eps*fu).imag/eps; DV=gVu-(gb/2)[:,None]*(D@gV)              # ingoing null derivative of gV
    th=x*b; ps=(o.A@A2@W)/pu[:,None]
    dth=I-o.A; phi_in=lambda hh:o.A@hu(o,hh)-o.geo(hh)[2]/2*(o.B@hh); zt=lambda hh:-2*x*phi_in(hh)/o.geo(hh)[2]
    dz=np.array([ddir(zt,h,e) for e in I]).T; mm=lambda hh:o.geo(hh)[2]/o.geo(hh)[1]
    dm1=np.array([ddir(mm,h,e) for e in I]).T; z=zt(h+0j).real
    F={}; E=lambda X:Ev@X
    F['V>=0']=q3; F['V_r>=0 (outgoing null derivative)']=E(W); F['V>=0, ingoing null derivative >=0']=np.vstack([q3,(E(DV)*xi(3))]); F['V>=0, ingoing null derivative <=0']=np.vstack([q3,-(E(DV)*xi(3))])
    F['V_r>=0, ingoing null derivative >=0']=np.vstack([E(W),(E(DV)*xi(3))]); F['V_r>=0, ingoing null derivative <=0']=np.vstack([E(W),-(E(DV)*xi(3))])
    for p in (1,2,3): F['V>=0, V/r^%d nondecreasing'%p]=np.vstack([q3,E(W)-p*q3])
    F['V>=0, V/r^3 nonincreasing']=np.vstack([q3,3*q3-E(W)])
    if (pu[1:]*pu[:-1]>0).all(): F['psi>=0, psi_r>=0']=np.vstack([E(ps)*np.sign(pu[0])*xi(2),E(D@ps)*np.sign(pu[0])*xi(1)]); F['w/phi_u^2 nondecreasing, w>=0']=np.vstack([E(W),E(D@(W/pu[:,None]**2))])
    G={}; G['dm>=0, d_r dm>=0']=np.vstack([(E(n)*xi(3)),(E(D@n)*xi(2))]); G['dmu>=0']=-(E(dm1)*xi(2)); G['d(theta^2)(1-mu)>=0']=E((2*(1-m)*b)[:,None]*dth)*xi(1); G['d((1-mu)(theta^2+zeta^2))>=0']=(E((2*(1-m)*th)[:,None]*dth+(2*(1-m)*z)[:,None]*dz)*xi(2)); G['d(zeta^2)>=0']=E((2*z)[:,None]*dz)*xi(2)
    G['dh_r>=0']=E(D); G['dh_r>=0, dh_rr>=0']=np.vstack([E(D),E(D@D)])
    ms={'center line, w(0)>=0 over a half period':lambda K_:K_['W'][0],'past cone, V>=0 over a half period':lambda K_:(K_['o'].A[-1]*x**2)@K_['W']}
    rows={k:[] for k in ms}
    for s in np.arange(0,HE,HE/24):
        if s==0: Us,h1=I,h
        else:
            Us=hmap(B,S,K['T'],M,length=s,sign=1)[0]; h1=state(B,S,K['T']+s,M)[1]
        W1=wmaps(o,h1)[0]; r=dict(W=W1,o=o)
        for k in ms: rows[k].append(ms[k](r)@Us)
    for k in ms: F[k]=np.array(rows[k])
    return F,G
def run(tag,T,M=64,n=20):
    B,S=bgrun(tag,128,Tend=9.5); K=kit(B,S,T,M); o,h=K['o'],K['h']; P=K['P']; Fs,Gs=fams(K,o,h,B,S,M); w,X=lead(P); wl,L=lead(P.T); r=X[:,0].real; e=L[:,0].real; e/=e@r
    y,wq=np.polynomial.legendre.leggauss(100); y=(y+1)/2; Ev=o.ev(np.eye(M),y); Bs=np.polynomial.chebyshev.chebvander(2*o.x-1,n-1); U,s,Vt=np.linalg.svd(np.sqrt(wq/2)[:,None]*(Ev@Bs),full_matrices=False); Z=Bs@Vt.T/s
    hut=hu(o,h); tr=Z.T@((Ev@np.eye(M)).T*(wq/2)@(Ev@hut)); tr/=np.linalg.norm(tr); Nq=np.linalg.svd(tr[None])[2][1:].T
    print(tag[4:],'T %.2f n %d'%(K['T'],n)); P2=P@P
    for lab,fam,Y in (('modulo translation',Fs,Z),('full space',Gs,Z)):
        for nm,F in fam.items():
            a=nr(F@P@Y,F@Y); b=nr(F@P2@Y,F@Y); c=nr((e@Y)[None],F@Y)[0]; d=nr(-(e@Y)[None],F@Y)[0]; v=F@r; v=v/np.linalg.norm(F@Y,axis=1); v/=abs(v).max(); fr=max((v>-1e-6).mean(),(v<1e-6).mean())
            print('  %-46s r1 max %.3f med %.3f | r2 max %.3f med %.3f | rinf %.3f | mode in cone: %s (%.2f)'%(nm,a.max(),np.median(a),b.max(),np.median(b),min(c,d),fr==1,fr),flush=True)
if __name__=='__main__':
    for tag,T in ((TAGS[0],4.86),(TAGS[0],4.3),(TAGS[0],4.6),(TAGS[0],5.2),(TAGS[0],5.6),(TAGS[1],4.36)): run(tag,T)
    run(TAGS[0],4.86,64,30)
