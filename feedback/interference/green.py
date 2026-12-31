"""Linear response in the smooth self-similar class: u=T^sigma U(z), T=-t, z=r/T in [0,1], sigma=-2+i w (Cartesian Weyl components), source T^(sigma-2) S(z).
(1-z^2)U''+(2/z+2(sigma-1)z)U'-(sigma(sigma-1)+l(l+1)/z^2)U=S, U regular at z=0 AND smooth at z=1.  sup-norm of the inverse, and its poles."""
import numpy as np, scipy.linalg as sl
def cheb(N):
    x=np.cos(np.pi*np.arange(N+1)/N);c=np.r_[2,np.ones(N-1),2]*(-1)**np.arange(N+1);X=np.tile(x,(N+1,1)).T;dX=X-X.T
    D=np.outer(c,1/c)/(dX+np.eye(N+1));D-=np.diag(D.sum(1));return (x+1)/2,2*D
def ops(l,s,N):
    z,D=cheb(N);q=2 if l else 1;Z=lambda a:np.diag(z**a)
    M=np.diag(z**q*(1-z**2))@D@D+np.diag(2*z**(q-1)+2*(s-1)*z**(q+1))@D-np.diag(s*(s-1)*z**q+(l*(l+1)*z**(q-2) if l else 0*z))
    return z,M,Z(q)
def norm(l,w,N=80): z,M,Z=ops(l,-2+1j*w,N);return np.abs(np.linalg.solve(M,Z)).sum(1).max()
if __name__=="__main__":
    ws=np.r_[0:10.01:.25,12:41:4]
    for l in range(0,13,1):
        a=[norm(l,w) for w in ws];b=[norm(l,w,110) for w in ws];print("l=%2d  sup over omega of |G|_inf = %.4f at omega=%.2f (N=110: %.4f); at omega=0: %.4f, at omega=40: %.4f"%(l,max(a),ws[np.argmax(a)],max(b),a[0],a[-1]))
    # poles in sigma: quadratic eigenvalue problem  M0+s M1+s^2 M2
    for l in (0,1,2,3):
        f=lambda s:ops(l,s,40)[1]
        M0=f(0.);M2=(f(1.)+f(-1.))/2-M0;M1=(f(1.)-f(-1.))/2;n=len(M0)
        ev=sl.eig(np.block([[np.zeros((n,n)),np.eye(n)],[-M0,-M1]]),np.block([[np.eye(n),np.zeros((n,n))],[np.zeros((n,n)),M2]]),right=False)
        ev=ev[np.isfinite(ev)];ev=ev[(abs(ev)<6.5)&(ev.real>-2.6)];print("l=%d poles sigma with Re sigma>-2.6, |sigma|<6.5:"%l,np.round(np.sort_complex(ev),3))
