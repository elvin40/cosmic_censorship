"""Leading rates by subspace iteration: apply the half-period map k times to all inputs of Chebyshev degree < m, take the leading r-dimensional range, diagonalize the map on it.
Smooth inputs are propagated accurately; the smoothing of the map removes grid modes. Printed: rate(arg/pi; relative residual |Yv-zv|/|zv|).
usage: sub.py sol M steps kinds m k r"""
from near import *
def leading(o,Y,m,k,r):
    b=len(Y)//o.M; C=np.kron(np.eye(b),o.Vi)@Y@np.kron(np.eye(b),o.V); j=np.concatenate([np.arange(m)+i*o.M for i in range(b)]); Z=np.eye(len(C))[:,j]
    for i in range(k): Z=C@Z; Z/=np.linalg.norm(Z)
    U=np.linalg.svd(Z,full_matrices=False)[0][:,:r]; w,v=np.linalg.eig(U.T@C@U); v=U@v; q=np.argsort(-abs(w)); out=[]
    for i in q:
        if w[i].imag<-1e-13: continue
        e=np.linalg.norm(C@v[:,i]-w[i]*v[:,i])/np.linalg.norm(w[i]*v[:,i]); out.append((np.log(abs(w[i]))/o.H,abs(np.angle(w[i]))/np.pi,e))
    return out,v[:,q],w[q]
if __name__=='__main__':
    n,M,st=map(int,sys.argv[1:4]); o=Op(n,M)
    for q in sys.argv[4].split(','):
        kind,l=q.split(':'); l=int(l); Y=halfmap(o,kind,l,st,HERE+'/data/map_%d_%s%d_M%d_s%d.npz'%(n,kind,l,M,st))
        for m in eval('['+sys.argv[5]+']'):
            for k in eval('['+sys.argv[6]+']'):
                for r in eval('['+sys.argv[7]+']'): print('sol',n,kind,'l',l,'M',M,'s',st,'m',m,'k',k,'r',r,' '.join('%+.4f(%.3f;%.0e)'%z for z in leading(o,Y,m,k,r)[0][:6]),flush=True)
