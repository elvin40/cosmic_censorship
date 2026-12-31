"""A. Bridge: ray form restricted to polynomials against the spectral form; degree -> infinity; essential norm of P^k on L2 against the local factor at the cone. B. The cone has one functional and one number: scan them."""
from rcommon import *
from multiprocessing import Pool
def lim(a):
    tag,T,M,N,gam=a; B,S=bgrun(tag,128,Tend=T+.4); K=spectral(B,S,T,M); D=ray_forms(K,B,N,gam); q0,q1=D['q']; L=np.linalg.cholesky(mass(D['X'])).T; YY=L@D['Y']; r=[]; full=marg(q0,q1)
    for n in (16,32,48,64,100,150,200,300):
        F=YY.T@(L@legendre(D['X'],n)); F=np.linalg.qr(F)[0]; a0,a1=F.T@q0@F,F.T@q1@F; m=marg(a0,a1); r.append((n,round(m[0]*m[3]/full[3],4)))
    t=full[1]; w,V=np.linalg.eigh(q1-t*q0); f=D['Y']@V[:,0]; x=D['X']; j=[int(np.searchsorted(x,z)) for z in (.05,.2,.3,.38,.395,.41,.42,.45,.46,.6,.8,.9,.97,.995)]; 
    return 'rays %d g %.2f T %.3f: margin by polynomial degree %s; all grid functions %.4f\n   minimizer at x=.05 .2 .3 .38 .395 .41 .42 .45 .46 .6 .8 .9 .97 .995: %s'%(N,gam,K['T'],r,full[0],np.round(f[j]/abs(f).max(),2))
def ess(k):
    T=TX[0]; B,S=bgrun(TAGS[0],128,Tend=T+k*HE+.4); K=spectral(B,S,T,64); X,x,Pr,lo=rays(K,B,1000,sign=(-1)**k,Tlen=k*HE); M0,M1=mass(X),mass(x); L0,L1=np.linalg.cholesky(M0).T,np.linalg.cholesky(M1).T; q=np.linalg.qr(L0@np.polynomial.legendre.legvander(2*X-1,39))[0]; A=L1@Pr@np.linalg.inv(L0); A=A-(A@q)@q.T; s=np.linalg.svd(A,compute_uv=False)
    c=np.diag(Pr[:,lo:]) if False else None; dX=np.gradient(x,X[lo:]); j=len(x)-1; return 'P^%d: rays that stay: x0>%.4f; norm on data orthogonal to degree<40: %.2f, per half echo %.2f; ray stretch at the cone %.4f = e^{%.4f} per half echo'%(k,X[lo],s[0],s[0]**(1/k),dX[-1],np.log(dX[-1])/k/HE)
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(lim,[(TAGS[0],TX[0],64,800,1.5),(TAGS[0],TX[0],64,1200,1.5),(TAGS[0],4.86,64,800,1.24)]): print(r,flush=True)
        for r in p.imap(ess,(1,2,3)): print(r,flush=True)
    B,S=bgrun(TAGS[0],128,Tend=6.6); C=np.geomspace(.3,30,60); TT=np.geomspace(60,6000,30); rng=np.random.default_rng(5); unit=lambda v:v/np.linalg.norm(v)
    def best(l,A,G1,C=C):      # cone |f|^2<=c l(f)^2 with |l|=1: c=1/cos^2(half angle)
        l=unit(l); lp=l@A; b=(-9,0,0)
        for c in 1+C:
            q0=np.outer(l,l)-np.eye(len(l))/c; q1=np.outer(lp,lp)-G1/c; nm=1-1/c if c>2 else 1/c
            for t in TT[::3]: b=max(b,(np.linalg.eigvalsh(q1-t*q0)[0]/(t*nm),c,t))
        return b
    C=np.geomspace(.1,40,18)
    print('best cone of the form |f|<=const*V_f(x1): margin, opening half angle about the Riesz vector of l, by phase and x1; last: l=left eigenvector')
    for T in np.r_[4.0:5.7:.1,TX[0],4.86]:
        K=spectral(B,S,T,64); s=Spec(K,24); A=s.sZ.T@s.PZ; G1=s.PZ.T@s.PZ; w2,U=np.linalg.eig(A.T); e=unit(U[:,abs(w2).argmax()].real); r=[]
        for x1 in (.3,.45,.6,.8,1.): l=unit(s.ell(x1)@s.Z); b=best(l,A,G1,C); r.append('%.1f: %+.3f (%.0f, off %.0f)'%(x1 if x1!=.45 else .45,b[0],np.degrees(np.arccos(b[1]**-.5)),np.degrees(np.arccos(min(1,abs(l@e))))))
        b=best(e,A,G1,C); print(' T %.3f '%T,' | '.join(r),'| left vector %+.3f (%.0f)'%(b[0],np.degrees(np.arccos(b[1]**-.5))),flush=True)
        if abs(T-TX[0])<1e-9 or T==4.86:
            for ang in (10,20,25,30,40,50):
                for d in (0,1.):
                    ms=[]
                    for _ in range(60): z=rng.normal(size=len(e))/(1+np.arange(len(e)))**d; z-=e*(e@z); ms.append(best(np.cos(np.radians(ang))*e+np.sin(np.radians(ang))*unit(z),A,G1,C)[0])
                    print('     random l at %d deg from the left vector, decay %g: works %.0f %%, median margin %+.3f'%(ang,d,100*np.mean(np.array(ms)>0),np.median(ms)),flush=True)
