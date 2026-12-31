"""Same linearization as vs.linearize, points in parallel threads (one process)."""
import sys; sys.path.insert(0,'<repo>/feedback/vertex_search')
import vs, numpy as np, numba as nb, os
from vs import unpack,inv4,chris,ricci,gauge
@nb.njit(parallel=True,error_model='numpy')
def linearize(U):
    P=U.shape[0]; R=np.zeros((P,10)); D=np.zeros((P,10,100)); E=np.zeros((P,4,100)); eps=1e-30
    for p in nb.prange(P):
        o=np.zeros(10,np.complex128); q=np.zeros(4,np.complex128); j=U[p].astype(np.complex128)
        g=np.zeros((4,4),np.complex128); d=np.zeros((4,4,4),np.complex128); h=np.zeros((4,4,4,4),np.complex128)
        unpack(j,g,d,h); G=inv4(g); lo,up=chris(G,d); ricci(j,o); R[p]=o.real
        for k in range(100):
            j[k]+=1j*eps; ricci(j,o); D[p,:,k]=o.imag/eps
            if k%10<4: gauge(j,G,up,q); E[p,:,k]=q.imag/eps
            j[k]=U[p,k]
    return R,D,E
def use(n=6):
    nb.set_num_threads(n); vs.linearize=linearize
if __name__=='__main__':
    import time; S=vs.Solver(8,True); c=S.fit(vs.KAS); U=S.J@c; a=vs.linearize(U); nb.set_num_threads(6); b=linearize(U); print(max(abs(x-y).max() for x,y in zip(a,b)),len(U))
    for f in (vs.linearize,linearize): t=time.time(); [f(U) for _ in range(5)]; print((time.time()-t)/5)
    t=time.time(); S.system(c); print('system',time.time()-t); A,_=S.system(c); t=time.time(); np.linalg.svd(A,full_matrices=False); print('svd',time.time()-t,A.shape); t=time.time(); H=A.T@A; np.linalg.solve(H+np.eye(len(H)),A.T@_); print('normal',time.time()-t)
