"""Leading rates of the half-period map compressed to polynomials of degree < m (in sg) by the ORTHOGONAL projection of the norm
  |F|^2 = int x^{2l}F^2 dsg + C0^2 int exp(-2(sg/WD)^2) (WD^k d_sg^k F/k!)^2 dsg      (x at tau=0).
In this norm high-degree polynomials are contracted (derivatives gain e^{-(1-<a>)H} each at C), so truncation gives no false modes.
usage: orth.py sol M steps kinds m-list k-list"""
from near import *
C0,WD=[float(q) for q in os.environ.get('NORM','.1,.2').split(',')]
def compress(o,Y,l,k,mmax):
    b=len(Y)//o.M; C=np.kron(np.eye(b),o.Vi)@Y@np.kron(np.eye(b),o.V); M=o.M; q,wq=np.polynomial.legendre.leggauss(M+l+k+10); s=(q+1)/2; Vq=Ch.chebvander(q,M-1)
    e=np.exp(2j*np.pi*o.k*0.); xc=o.Vi@np.real(e@o.f['x']); x=Vq@xc; dk=Vq[:,:M-k]@(Ch.chebder(np.eye(M),k)*2.**k); sc=C0*WD**k/max(1,np.prod(np.arange(1,k+1)))
    W=np.vstack([(np.sqrt(wq/2)*x**l)[:,None]*Vq,(sc*np.sqrt(wq/2)*np.exp(-(s/WD)**2))[:,None]*dk]); R=np.linalg.qr(W[:,:mmax],mode='r')
    j=np.concatenate([np.arange(mmax)+i*M for i in range(b)]); T=np.linalg.qr(W,mode='r')    # nested: leading block of T is R up to signs
    Th=np.kron(np.eye(b),T); Z=Th@C[:,j]; Rb=np.kron(np.eye(b),T[:mmax,:mmax]); return sl.solve_triangular(Rb.T,Z[np.concatenate([np.arange(mmax)+i*M for i in range(b)])].T,lower=True).T,b
def rates(Cm,b,mmax,m,H,nout=6):
    j=np.concatenate([np.arange(m)+i*mmax for i in range(b)]); w,v=np.linalg.eig(Cm[np.ix_(j,j)]); q=np.argsort(-abs(w)); w,v=w[q],v[:,q]
    return [(np.log(abs(z))/H,abs(np.angle(z))/np.pi,abs(v[:,i].reshape(b,m))[:,-m//4:].max()/abs(v[:,i]).max()) for i,z in enumerate(w) if z.imag>-1e-13][:nout]
if __name__=='__main__':
    n,M,st=map(int,sys.argv[1:4]); o=Op(n,M); ms=eval('['+sys.argv[5]+']')
    for q in sys.argv[4].split(','):
        kind,l=q.split(':'); l=int(l); Y=halfmap(o,kind,l,st,HERE+'/data/map_%d_%s%d_M%d_s%d.npz'%(n,kind,l,M,st))
        for k in eval('['+sys.argv[6]+']'):
            Cm,b=compress(o,Y,l,k,max(ms))
            for m in ms: print('sol',n,kind,'l',l,'M',M,'s',st,'k',k,'m',m,' '.join('%+.4f(%.3f;%.0e)'%z for z in rates(Cm,b,max(ms),m,o.H)),flush=True)
