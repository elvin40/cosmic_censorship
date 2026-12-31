"""Same system on ingoing rays (second order; Bondi time; outer ray at r=RM instead of null infinity).
A: scalar collapse: share of the symplectic form at null infinity / on the last cones before the event horizon.
C: sigma model, coupling al: convergence to the visible attractor, share of the core r < q*delta, delta = 2/F_r(center).
usage: attract.py C A al n ;  attract.py A A n"""
import sys, numpy as np
e=1e-30; RM=1e5
def cum(x): return np.concatenate(([0.],np.cumsum(x)))
def geom(r,F,al,sig):
    # r,F include the centre node 0
    dr=np.diff(r); dF=np.diff(F); rm=.5*(r[1:]+r[:-1]); Fm=.5*(F[1:]+F[:-1])
    lg=al*cum(rm*dF*dF/dr); lg=lg-lg[-1]; g=np.exp(lg); gm=np.exp(.5*(lg[1:]+lg[:-1]))
    h=gm*(1-2*al*np.sin(Fm)**2) if sig else gm
    V=cum(h*dr); gb=np.empty_like(V); gb[1:]=V[1:]/r[1:]; gb[0]=g[0]
    I=cum(.5*(gb[1:]+gb[:-1])*dF-(gm*np.sin(2*Fm)/rm*dr if sig else 0))
    rFr=np.empty_like(F); s=dF/dr; rFr[1:-1]=r[1:-1]*(s[:-1]*dr[1:]+s[1:]*dr[:-1])/(dr[1:]+dr[:-1]); rFr[0]=0; rFr[-1]=-F[-1]
    return g,gb,I,rFr
def centre(r,F,sig):
    if sig: return 0*F[0]
    a,b,c=r[1:4]; return F[1]*b*c/((a-b)*(a-c))+F[2]*a*c/((b-a)*(b-c))+F[3]*a*b/((c-a)*(c-b))
def rhs(r,Fs,al,sig):
    out=[];xi=[]
    for F in Fs:
        F=F.copy(); F[0]=centre(r,F,sig); g,gb,I,q=geom(r,F,al,sig); gR=gb.real
        k=np.zeros_like(F); k[1:]=(I[1:]+(gb-gR)[1:]*q[1:])/(2*r[1:]); out.append(k)
        xi.append((r[-1]*F[-1],.5*(gb[-1]*q[-1]+I[-1])))
    return -.5*gR*(r>0),out,(xi[0][0].imag*xi[1][1].imag-xi[1][0].imag*xi[0][1].imag)/e**2
def mesh(V,n):   # clustered at the ray V that reaches the centre at the singular point
    y=np.concatenate((V-V*np.geomspace(1,1e-5,n),V+V*np.geomspace(1e-5,1,n),V*np.geomspace(2,RM/V,n//2)[1:]))
    return np.concatenate(([0.],np.unique(y)[1:]))
def run(V,n,f0,h1,h2,al,sig,U,cb,crit=0):
    r=mesh(V,n); Fs=[f0(r)+1j*e*h(r) for h in (h1,h2)]; u=0; fl=0; O0=None; step=0
    while u<U and len(r)>30:
        while r[1]<.25*(r[2]-r[1]): r=np.delete(r,1); Fs=[np.delete(F,1) for F in Fs]
        for F in Fs: F[0]=centre(r,F,sig)
        k1,f1,q1=rhs(r,Fs,al,sig)
        p=[F.imag*r/e for F in Fs]; c=cum(p[0][:-1]*p[1][1:]-p[0][1:]*p[1][:-1]); O0=c[-1] if O0 is None else O0
        if cb(u,r,Fs,c,fl,O0,k1) : break
        dt=min(.4*r[1]/max(-k1[1],1e-300),.02*r[min(len(r)-1,12)]/abs(k1[1])*4,U-u+1e-15)
        k2,f2,q2=rhs(r+dt/2*k1,[F+dt/2*k for F,k in zip(Fs,f1)],al,sig)
        r=r+dt*k2; Fs=[F+dt*k for F,k in zip(Fs,f2)]; fl+=dt*q2; u+=dt; step+=1
    return u
b1=lambda r:np.exp(-(r-.6)**2); b2=lambda r:np.exp(-(r-1.4)**2/.8)
if __name__=='__main__':
  kind,A=sys.argv[1],float(sys.argv[2])
  if kind=='C':
    al=float(sys.argv[3]); ns=[int(x) for x in sys.argv[4:]]; V=4.
    for it in range(10):
        S=[None,1e9]
        def cb(u,r,Fs,c,fl,O0,k):
            d=2/(Fs[0].real[1]/r[1])
            if 0<d<S[1]: S[0],S[1]=u,d; S.append(r[1])
            return d>0 and d<max(4*r[1],2e-5)
        # follow the ray label: record which initial label sits at r = d/2 when delta is smallest
        r0=mesh(V,300); lab=[None]
        def cb2(u,r,Fs,c,fl,O0,k):
            z=cb(u,r,Fs,c,fl,O0,k); n0=len(r0)-len(r)
            if S[1]<1e9 and u==S[0]: lab[0]=np.interp(S[1]/2,r[1:],r0[1+n0:])
            return z
        run(V,300,lambda r:A*r*np.exp(-(r-1)**2),lambda r:r*b1(r),lambda r:r*b2(r),al,True,8.,cb2)
        print('V',V,'->',lab[0],'delta min',S[1]); 
        if abs(lab[0]/V-1)<1e-4: V=lab[0]; break
        V=lab[0]
    for n in ns:
        print('sigma model al=%g A=%g n=%d V=%.6f'%(al,A,n,V)); print('  u        delta     Omega_u   flux      defect   core(.25)  core(.5)   core(1)   slope(.5) F(d/4) F(d/2) F(d) F(2d)')
        last=[1e9,None,None]
        def cb(u,r,Fs,c,fl,O0,k):
            d=2/(Fs[0].real[2]/r[2])
            if not 0<d<last[0]*.6: return 0<d<1e-4
            co=np.interp(np.array([.25,.5,1])*d,r,c); s=np.log(co[1]/last[1])/np.log(d/last[0]) if last[1] else np.nan
            print('%9.6f %.3e %9.5f %9.5f %8.1e %10.3e %10.3e %10.3e %7.3f '%(u,d,c[-1],fl,c[-1]+fl-O0,*co,s)+' '.join('%.4f'%z for z in np.interp(np.array([.25,.5,1,2])*d,r,Fs[0].real)),flush=True)
            last[0],last[1]=d,co[1]
        run(V,n,lambda r:A*r*np.exp(-(r-1)**2),lambda r:r*b1(r),lambda r:r*b2(r),al,True,8.,cb)
  if kind=='A':
    for n in map(int,sys.argv[3:]):
        print('scalar A=%g n=%d'%(A,n)); print('   u     M      g(centre)  min gb   Omega_u   flux    defect  | cumulative Omega at r/2M = .5 .9 1.1 1.5 3')
        nx=[0.]
        def cb(u,r,Fs,c,fl,O0,k):
            if u<nx[0]: return False
            nx[0]+=1.; g,gb,I,q=geom(r,Fs[0],1.,False); V_=(gb*r).real; M=.5*(1-gb[np.searchsorted(r,2e3)].real)*r[np.searchsorted(r,2e3)]
            print('%6.2f %8.5f %9.2e %9.2e %9.5f %9.5f %8.1e |'%(u,M,g[0].real,gb.real.min(),c[-1],fl,c[-1]+fl-O0),' '.join('%.4f'%z for z in np.interp(np.array([.5,.9,1.1,1.5,3])*2*M,r,c)),flush=True)
            return g[0].real<.017
        run(6.,n,lambda r:A*r*np.exp(-(r-1)**2),b1,b2,1.,False,40.,cb)
