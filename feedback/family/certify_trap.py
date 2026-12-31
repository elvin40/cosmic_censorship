"""Trapping criterion at fixed (eps,c): sign of three trigonometric polynomials on the whole torus, bounded by grid values + |gradient| h + M2 h^2/2,
M2 from the (finite) Fourier coefficients. Floating point with explicit margin; not directed rounding.
Family 1: r0=0, |x|=1, angle (al,phi). Family 2: discs, r0=cos^2 b, x=sin b (cos phi,sin phi): by scaling this is every disc sigma=h(x)+const in the slice, |x| from 0 to infinity."""
import numpy as np, json, sys
import trap
from trap import split, geom, poly2, poly4, sq
def raw(X,al,r0,A,h4,h2,Q,ep,cc):
    n=len(X); co=lambda M:(M[0,0],2*M[0,1],M[1,1]); R,gR,hR=poly2(co(A),X); R=R+r0; v4=poly4(h4,X); v2=poly2(h2,X); z=r0[:,None]
    gh=-.5*R[:,None]*gR+v4[1]+z*v2[1]; hh=-.5*(np.einsum('ni,nj->nij',gR,gR)+R[:,None,None]*hR)+v4[2]+z[...,None]*v2[2]
    _,gq,hq=sq(poly2(co(Q),X)); ca,sa=np.cos(al)[:,None],np.sin(al)[:,None]
    a=np.zeros((n,4)); a[:,0]=1; a[:,1:3]=-gR; b=np.zeros((n,4)); b[:,3]=ca[:,0]; b[:,1:3]=-ca*gh+sa*gq
    Ha=np.zeros((n,4,4)); Ha[:,1:3,1:3]=-hR; Hb=np.zeros((n,4,4)); Hb[:,1:3,1:3]=-ca[...,None]*hh+sa[...,None]*hq
    g,G,Ga=geom(np.column_stack([R,X]),ep,cc); Ha-=np.einsum('nabc,na->nbc',Ga,a); Hb-=np.einsum('nabc,na->nbc',Ga,b)
    ua=np.einsum('nij,nj->ni',G,a); ub=np.einsum('nij,nj->ni',G,b); aa=np.sum(ua*a,1); ab=np.sum(ua*b,1); bb=np.sum(ub*b,1); det=aa*bb-ab**2; o=lambda p,q:np.einsum('ni,nj->nij',p,q); e=lambda v:v[:,None,None]
    N=e(bb)*o(ua,ua)+e(aa)*o(ub,ub)-e(ab)*(o(ua,ub)+o(ub,ua)); Pd=e(det)*G-N; ta=np.einsum('nij,nij->n',Pd,Ha); tb=np.einsum('nij,nij->n',Pd,Hb)   # = det * trace
    S=(ep+cc)*X[:,0]**2+(ep-cc)*X[:,1]**2; D=R*R+S*S
    return -aa*D, -det*D**2, ta*D**5, (bb*ta**2-2*ab*ta*tb+aa*tb**2)*D**6           # all must be >0 (ta carries the factor det<0)
def field(fam,p,ep,cc,n1,n2):
    A,Q,h4,h2=split(p,ep,cc); u=np.arange(n1)*2*np.pi/n1; f=np.arange(n2)*np.pi/n2      # period pi in phi
    U,P=np.meshgrid(u,f,indexing='ij'); U,P=U.ravel(),P.ravel(); c,s=np.cos(P),np.sin(P)
    if fam==1: X=np.stack([c,s],1); o=raw(X,U,0*U,A,h4,h2,Q,ep,cc)
    else: X=np.stack([c,s],1)*np.sin(U)[:,None]; o=raw(X,np.full(U.shape,0. if fam==2 else np.pi),np.cos(U)**2,A,h4,h2,Q,ep,cc)
    return [v.reshape(n1,n2) for v in o]
def bound(v,sel,n=8192):
    n1,n2=v.shape; F=np.fft.fft2(v)/(n1*n2); k1=np.fft.fftfreq(n1,1/n1)[:,None]; k2=2*np.fft.fftfreq(n2,1/n2)[None]
    a=np.abs(F); tail=a[(np.abs(k1)>.4*n1)|(np.abs(k2)>.8*n2)].sum()/a.sum()
    F=np.where(a>1e-14*a.max(),F,0); drop=a[a<=1e-14*a.max()].sum(); M=np.abs(F); m=[(M*k1**2).sum(),(M*np.abs(k1*k2)).sum(),(M*k2**2).sum()]
    def up(G): Z=np.zeros((n,n//2),complex); i=np.fft.fftfreq(n1,1/n1).astype(int)%n; j=np.fft.fftfreq(n2,1/n2).astype(int)%(n//2); Z[np.ix_(i,j)]=G; return np.fft.ifft2(Z).real*n*(n//2)
    h=np.pi/n; low=up(F)-h*(np.abs(up(1j*k1*F))+np.abs(up(1j*k2*F)))-h*h/2*(m[0]+2*m[1]+m[2])-drop; t=np.arange(n)*2*np.pi/n
    val=up(F); r=(sel(t)); return low[r].min(),val[r].min(),val.max(),tail
if __name__=='__main__':
    fn,key=sys.argv[1:3]; d=json.load(open(fn))[key]; p=np.round(np.array(d["p"]),3); ep,cc=d['eps'],d['c']; print('eps',ep,'c',cc,'p',p.tolist())
    ok=True
    for fam,nm,sel in ((1,'tube-to-disc family al in[0,pi]',lambda t:t<=np.pi+.01),(2,'upper discs',lambda t:t<=np.pi/2+.01),(3,'lower discs',lambda t:t<=np.pi/2+.01)):
        for q,v in zip(('-aa','-det','ta','|H|^2 timelike'),field(fam,p,ep,cc,192,96)):
            l,m,M,tail=bound(v,sel); ok&=l>0; print(f'  {nm:34s}{q:16s} lower bound {l:.4g}  grid min {m:.4g} max {M:.3g} spectral tail {tail:.1e}',flush=True)
    print('  ALL POSITIVE' if ok else '  NOT ESTABLISHED')
