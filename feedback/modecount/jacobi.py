"""check: nu-zeros of J_nu(Z) = minus the eigenvalues of the self-adjoint Jacobi matrix diag(k), k>=1, off-diagonal -Z/2"""
from bessel import *
Z,H=14.862,7.506; k=np.arange(1,200); e=np.linalg.eigvalsh(np.diag(k*1.)+np.diag([-Z/2]*198,1)+np.diag([-Z/2]*198,-1)); r=1-L0/H*e; a=rates(Z,H); b=r[:len(a)]; print(a,b); assert abs(a-b).max()<1e-8
