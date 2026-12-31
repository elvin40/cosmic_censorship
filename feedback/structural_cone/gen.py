"""Test 2. Continuous-time version in the comoving frame x=r/r_c, t=-log r_c: h_t=F(h)=(gam-x)h_x+p theta, gam=gb/gb(1), p=gam_x.
q(f)=<e,f>^2-c^2|f|^2, e=axis/|axis|. Condition at one instant: exists s with q' - 2 s q >= 0. Reports max_s min eig (units of |f|^2 per unit t)."""
from sc import *; from circ import css
from scipy.optimize import minimize_scalar
eps=1e-30
def F(o,h): b,g,gb=o.geo(h); gam=gb/gb[-1]; return (gam-o.x)*(o.D@h)+(o.D@gam)*(o.x*b)
def Lc(o,h): return np.array([F(o,h+1j*eps*e).imag/eps for e in np.eye(o.N)]).T
def hu_(o,h): return F(o,h)+o.x*(o.D@h)          # d_u h at fixed r, up to the factor gb(1)/(2 r_c)
def Qm(o,h,N,c,quot):                              # matrix of q and of |.|^2, analytic in h
    M=np.eye(o.N); a=h
    if quot: v=hu_(o,h); v=v/np.sqrt(v@N@v); M=M-np.outer(v,v@N)
    a=M@h; l=M.T@(N@a); G=M.T@N@M; return np.outer(l,l)/(a@N@a)-c*c*G,G
def inst(o,h,N,c,quot,dc2=0.):
    q=Qm(o,h,N,c,quot)[0]; dh=F(o,h); qd=(Qm(o,h+1j*eps*dh,N,c,quot)[0]).imag/eps+(lambda S:S+S.T)(q@Lc(o,h)); Z=reduced(N,[hu_(o,h)] if quot else []); A=Z.T@qd@Z; B=Z.T@q@Z; A=(A+A.T)/2; B=(B+B.T)/2
    f=lambda s:-np.linalg.eigvalsh(A-2*s*B)[0]; r=minimize_scalar(f,bounds=(-20,40),method='bounded'); return -r.fun,r.x
def norms(o,h):
    G=grams(o,h.real); return {k:G[k] for k in ('h_x^2','(1-x)h_x^2','theta^2','ray-integrated theta^2')}
def scan(o,h):
    a=o.geo(h)[1:]; m=a[0][-1]/a[1][-1]-1
    for quot in (0,1):
        for n,N in norms(o,h).items():
            r=[(*inst(o,h,N,c,quot),c) for c in CS]; b=max(r); print('   quot %d %-24s best margin %+.3f at s=%.2f, c=%.2f'%(quot,n,*b),'positive for c in',[q[2] for q in r if q[0]>0])
if __name__=='__main__':
    for k2 in (1/3,.5761319757,.6968790018,.7655895725):
        o,h,L,_=css(k2); w=np.sort(np.linalg.eigvals(Lc(o,h)).real)[::-1]; print('k2 %.4f a=%.3f comoving rates'%(k2,o.geo(h)[1][-1]/o.geo(h)[2][-1]-1),np.round(w[:5],3)); scan(o,h)
    B,S=bgrun(TAGS[0],128,Tend=7.8)
    for T in np.arange(4.0,5.72,.17):
        _,h,_,_,Tb=state(B,S,T,48); print('T %.2f'%Tb); scan(Ops(48),h)
