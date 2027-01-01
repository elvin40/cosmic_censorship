"""Common part. Uses quad.py, qp.py, forms.py of ../quadratic_passage by import (read only). Propagators are cached in $CACHE, outside the repository.
b = discrete functional (b@p), v = direction; both at the K+1 nodes of one half period tau = 0.75-H ... 0.75 (tau = time after the zero of theta reaches rho_c)."""
import os,sys; sys.dont_write_bytecode=True
J=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[J+'/../quadratic_passage']
from quad import *
G.update({'7A':('../../solution_6/st/s7A',576,52,11,.0005),'7f':('y7',640,58,11,.0005),'6f':('../../solution_6/st/s6C',640,54,11,.0012),'2g':('s2B',320,34,12,.006),'21f':('d21B',320,34,12,.006),'31f':('d31B',320,34,12,.006),'41f':('d41B',320,34,12,.006),'51f':('d51B',320,34,12,.006),'61f':('d61B',320,34,12,.006),'32f':('d32B',400,36,12,.006)})   # second state of solution 7, finer grids
def expo(b,t0,t1):
    n=max(1,int(round(abs(t1-t0)/b.dt))); dt=(t1-t0)/n; P=np.eye(b.N)
    for i in range(n): t=t0+(i+.5)*dt; A1,A2=(b.Lp(b.f((t+c*dt)/b.H)) for c in (-g3,g3)); P=expm(dt/2*(A1+A2)+np.sqrt(3)/12*dt**2*(A2@A1-A1@A2))@P
    return P
class Hp:
    """one half period: v_k = image of h_x from the previous exit, b_k = pullback of <h_x,.>_{w_x} at the exit"""
    def __init__(s,nm,K=96,start=.75):
        R=s.R=Run(nm,K,start); b=s.b=R.b; s.K=K; s.F=[R.f(k) for k in range(K+1)]; s.S=[R.seg(k) for k in range(K)]; s.tau=R.tau; s.x=b.x
        wx=s.wx=wt(b,s.F[K],(2.,-2.,1.)); Fx=Fr(R,K,(2.,-2.,1.),f=s.F[K]); e=Fx.r*Fx.u/Fx.nh; s.B=[None]*(K+1); s.B[K]=e/np.linalg.norm(e)
        for k in range(K-1,-1,-1): q=s.S[k].T@s.B[k+1]; s.B[k]=q/np.linalg.norm(q)
        q=s.F[0]['hx'].copy(); s.v=[q]
        for k in range(K): q=s.S[k]@q; q=q-s.proj(k+1,q)*s.F[k+1]['Vx']; q/=np.linalg.norm(np.sqrt(b.Q)*q); s.v.append(q)
    def proj(s,k,q):
        """coefficient of V_x that minimizes sum |B_k||q-cV_x| (weighted median)"""
        V=s.F[k]['Vx']; m=abs(s.B[k]*V); j=m>1e-14*m.max()
        if not j.any(): return 0.
        r=q[j]/V[j]; o=np.argsort(r); c=np.cumsum(m[j][o]); return r[o][np.searchsorted(c,c[-1]/2)]
    def coh(s,k,q,B=None):
        """|b(q)| / min_c sum |b||q-cV_x| : largest cosine of the two directions over all multiplication weights, modulo V_x; and q-cV_x"""
        B=s.B[k] if B is None else B; z=q-s.proj(k,q)*s.F[k]['Vx']; return abs(B@z)/(abs(B)@abs(z)),z
