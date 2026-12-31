"""Coupling form of the characteristic equation. W_t=L0 W + eps M W, -W(H)=z W(0). With V_z F = M (d_t - L0)^{-1}_z F the condition is: 1/eps is an eigenvalue of V_z. Prints the three largest eigenvalues of V_z on |z|=exp(cH)
and the winding number of prod(1-kappa_j) over the largest eigenvalues, against the direct count of multipliers of the map outside the circle."""
from cases import *; from multiprocessing import Pool; from scipy.sparse.linalg import eigs,LinearOperator
def setup(b,be,cfl=.8):
    n=int(np.ceil(b.H/(cfl*b.d))); dt=b.H/n; I=np.eye(b.G.N); A,Ms=[],[]; g=lambda t:(lambda q:(q[0]+q[1],q[2]))(b.L(t,be,parts=True)); l0=g(b.t0); Ms.append(l0[1]); P=I
    for k in range(n):
        lm=g(b.t0+(k+.5)*dt)[0]; l1=g(b.t0+(k+1)*dt); k1=l0[0]; k2=lm@(I+dt/2*k1); k3=lm@(I+dt/2*k2); k4=l1[0]@(I+dt*k3); a=I+dt/6*(k1+2*k2+2*k3+k4); A.append(a); Ms.append(l1[1]); P=a@P; l0=l1
    return dict(A=A,M=Ms,P0=-P if b.alt else P,n=n,dt=dt,N=b.G.N,sg=-1. if b.alt else 1.)
def kap(S,z,k=3):
    n,N,dt,A,M=S['n'],S['N'],S['dt'],S['A'],S['M']; R=np.linalg.inv(z*np.eye(N)-S['P0'])
    def f(v):
        F=v.reshape(n+1,N); y=np.zeros(N,complex)
        for j in range(n): y=A[j]@(y+dt/2*F[j])+dt/2*F[j+1]
        y=R@(S['sg']*y); out=np.empty((n+1,N),complex); out[0]=M[0]@y
        for j in range(n): y=A[j]@(y+dt/2*F[j])+dt/2*F[j+1]; out[j+1]=M[j+1]@y
        return out.ravel()
    w=eigs(LinearOperator(((n+1)*N,)*2,matvec=f,dtype=complex),k=k,which='LM',return_eigenvectors=False,tol=1e-6,v0=np.random.default_rng(0).normal(size=(n+1)*N)+0j); return w[np.argsort(-abs(w))]
def job(q):
    nm,cf,d=q; b=make(nm,10.,d); a=b.amean(); be=.8*min(a/(1-a),1); S=setup(b,be); c=cf*a; m=16; ph=np.exp(1j*np.pi*np.arange(m+1)/m); W=np.array([kap(S,np.exp(c*b.H)*u) for u in ph])
    full=np.linalg.eigvals(b.map(be,(1.,))[0]); cnt=int((abs(full)>np.exp(c*b.H)).sum()); pr=np.prod(1-W,1); wd=2*np.sum(np.angle(pr[1:]/pr[:-1]))/2/np.pi      # z -> conj symmetry doubles
    return '%-13s d=%.2f c=%.2f<a> | count outside %d, winding of prod(1-kappa) %.2f | kappa at z>0: %s | z<0: %s | max |kappa1| %.3f at angle %.2f pi, max |kappa1| for angle>=pi/8 %.3f, max |kappa2| %.3f | min |prod(1-kappa)| %.3f'%(nm,d,cf,cnt,-wd,np.round(W[0],3),np.round(W[-1],3),abs(W[:,0]).max(),np.argmax(abs(W[:,0]))/m,abs(W[2:,0]).max(),abs(W[:,1]).max(),abs(pr).min())
if __name__=='__main__':
    with Pool(8) as p:
        for r in p.imap(job,[(n,c,d) for n in ['path %g'%s for s in (.2,.4,.6,.8,.9,.95,1.,1.05)]+['rough 8','rough 11','rough 16','rough 20','rough 22','long 3 1.8 0','long 4 1.8 0','css 0.3333333333','css 0.57613','css 0.69688'] for c in (1.2,1.8) for d in (.05,)]+[(n,1.8,.03) for n in ('path 0.6','path 1','rough 11','long 3 1.8 0','css 0.57613')],1): print(r,flush=True)
