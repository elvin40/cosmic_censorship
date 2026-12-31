"""Certificate without a cone, checked in the ray discretization: smallest singular value of P0-z on mean-zero grid functions, both parts evaluated on the union grid."""
from rcommon import *
B,S=bgrun(TAGS[0],128,Tend=5.2); K=spectral(B,S,TX[0],64)
def intp(z,y):
    A=np.zeros((len(y),len(z))); j=np.clip(np.searchsorted(z,y),1,len(z)-1); th=(y-z[j-1])/(z[j]-z[j-1]); i=np.arange(len(y)); lo=y<=z[0]; A[i,j]=np.where(lo,0,th); A[i,j-1]=np.where(lo,0,1-th); A[lo,0]=1; return A
for N in (200,400,800):
    D=ray_forms(K,B,N); u=np.union1d(D['X'],D['x']); L=np.linalg.cholesky(mass(u)).T; A=L@intp(D['x'],u)@D['P0']@D['Y']; I=L@intp(D['X'],u)@D['Y']
    H0_,H1,H2=A.T@A,A.T@I,I.T@I
    print('rays',N,[(rho,round(min(np.sqrt(np.linalg.eigvalsh(H0_-z*H1.T.conj().T-np.conj(z)*H1.T+rho**2*H2)[0]) for z in rho*np.exp(1j*np.linspace(0,np.pi,9))),2)) for rho in (20,30,50,70)],flush=True)
