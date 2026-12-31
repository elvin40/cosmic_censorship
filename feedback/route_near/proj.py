"""Rates from the half-period map restricted to Chebyshev degree < m in sg (input and output). The exact map is smoothing on functions analytic at C, so this converges in m.
usage: proj.py sol M steps kinds m1,m2,.. ; needs data/map_*.npz from near.py"""
from near import *
def rates(o,Y,kind,l,m,nout=6):
    b=len(Y)//o.M; V=np.kron(np.eye(b),o.V); Vi=np.kron(np.eye(b),o.Vi); C=Vi@Y@V; j=np.concatenate([np.arange(m)+i*o.M for i in range(b)]); w,v=np.linalg.eig(C[np.ix_(j,j)]); q=np.argsort(-abs(w)); w,v=w[q],v[:,q]
    t=[abs(v[:,i].reshape(b,m))[:,-m//4:].max()/abs(v[:,i]).max() for i in range(len(w))]
    return [(np.log(abs(z))/o.H,abs(np.angle(z))/np.pi,tt) for z,tt in zip(w,t) if z.imag>-1e-13][:nout]
if __name__=='__main__':
    n,M,st=map(int,sys.argv[1:4]); o=Op(n,M)
    for q in sys.argv[4].split(','):
        kind,l=q.split(':'); l=int(l); fn=HERE+'/data/map_%d_%s%d_M%d_s%d.npz'%(n,kind,l,M,st); Y=halfmap(o,kind,l,st,fn)
        for m in map(int,sys.argv[5].split(',')): print('sol',n,kind,'l',l,'M',M,'s',st,'m',m,' '.join('%+.4f(%.3f;%.0e)'%z for z in rates(o,Y,kind,l,m)),flush=True)
