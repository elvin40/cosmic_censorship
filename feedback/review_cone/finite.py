"""Size of P0 - Pi P0 Pi (Pi = projection on mean-zero polynomials of degree<n) in L2, ray discretization; compare with the resolvent margin 21.5 and the cone margin 0.8. Leading eigenvalue of the finite matrix."""
from rcommon import *
B,S=bgrun(TAGS[0],128,Tend=5.2); K=spectral(B,S,TX[0],64); N=800
D=ray_forms(K,B,N); L0=np.linalg.cholesky(mass(D['X'])).T; L1=np.linalg.cholesky(mass(D['x'])).T
for n in (6,8,10,12,16,24,40):
    F=np.linalg.qr(L0@legendre(D['X'],n))[0]; G=np.linalg.qr(L1@legendre(D['x'],n))[0]; YY=L0@D['Y']; sg=np.sign(np.sum(F*(L0@legendre(D['X'],n)),0)); sh=np.sign(np.sum(G*(L1@legendre(D['x'],n)),0)); F*=sg; G*=sh
    A=G.T@D['PY']@(YY.T@F); R=D['PY']-G@A@(YY.T@F).T; w=np.linalg.eigvals(A); sm=min(np.linalg.svd(A-50*np.exp(1j*t)*np.eye(n-1),compute_uv=False)[-1] for t in np.linspace(0,np.pi,41))
    print('degree<%d: |P0-Pi P0 Pi| = %.2f; resolvent margin of the finite matrix at |z|=50: %.2f; eigenvalues outside 50: %s'%(n,np.linalg.norm(R,2),sm,np.round(w[abs(w)>50],2)))
