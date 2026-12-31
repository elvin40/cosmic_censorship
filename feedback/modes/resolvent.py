"""NUMERICAL: size of the resolvent of the half-period map on |z|=1 for the polar sector, norm int F'''^2+X'''^2 ds, finite sections (polynomials). Gives the precision that an exclusion of |z|>=1 by approximation of the period map needs."""
import polar as PL; from polar import *
PL.BR=('bp','np')
def run(l,n,deg,steps=80):
    S=Sys(n); Y=np.eye(2*n); h=2*np.pi/steps
    for i in range(steps): A1,A2=[S.gen((i+.5+e)*h,l,'polar',PL.P0)*mu for e in (-np.sqrt(3)/6,np.sqrt(3)/6)]; Y=sl.expm(h/2*(A1+A2)+np.sqrt(3)/12*h*h*(A2@A1-A1@A2))@Y
    Y[:n]*=-1; f=np.exp(-2*np.pi*mu*0); Vi=np.linalg.inv(S.V); C=np.kron(np.eye(2),Vi)@Y@np.kron(np.eye(2),S.V); ix=np.r_[np.arange(deg),n+np.arange(deg)]; C=C[np.ix_(ix,ix)]        # compression to degree<deg
    y,w=np.polynomial.legendre.leggauss(80); s=(1+y)/2; D3=np.array([Ch.chebval(y,Ch.chebder(Ch.chebmul(np.eye(deg)[i],Ch.chebpow([.5,.5],l+1)),3)*8) for i in range(deg)]).T; Gm=(D3*(w/2)[:,None]).T@D3; R=np.linalg.cholesky(Gm).T; R=np.kron(np.eye(2),R); M=R@C@np.linalg.inv(R)
    ev_=np.sort(abs(np.linalg.eigvals(C)))[::-1][:4]; r=[1/np.linalg.svd(np.exp(1j*t)*np.eye(2*deg)-M,compute_uv=False)[-1] for t in np.linspace(0,np.pi,241)]; print('l',l,'nodes',n,'degree',deg,'|z|',ev_.round(4),'norm of S %.1f'%np.linalg.norm(M,2),'max resolvent on |z|=1: %.1f'%max(r),'median %.1f'%np.median(r),flush=True)
for l in (2,3):
    for n,deg in ((36,16),(40,22),(44,28)): run(l,n,deg)
