"""Common part. Imports the modules of ../quadratic_join and ../quadratic_passage (read only). dump(name): one half period tau=0.75-H..0.75 on K+1 nodes:
v_k (image of h_x), b_k (pullback of <h_x,.>_{w_x}), background data and step matrices; cached in $CACHE outside the repository."""
import os,sys; sys.dont_write_bytecode=True
D0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D0+'/../quadratic_join']
from join import *            # Hp, Run, plateau, zeros, jve_log, Fw, pieces, nxt, data, un, dens, sm
K=96; NAMES='3 4 5C 6 7b'.split()
G.update({'5C':('../../solution_6/st/s5C',400,36,11,.003),'6A':('../../solution_6/st/s6A',576,46,11,.0012),'5D':('../../solution_6/st/s5C',560,44,12,.003),'6D':('../../solution_6/st/s6A',672,54,11,.0012),'7b':('../../solution_6/st/b7',576,52,11,.0005)})
def zero_time(tau,th):
    """last time before tau=-0.3 at which theta vanishes on C"""
    k=[i for i in range(1,len(tau)) if th[i]*th[i-1]<0 and tau[i]<-.2][-1]; return tau[k-1]+(tau[k]-tau[k-1])*th[k-1]/(th[k-1]-th[k])
def periodic(h,n=3):
    """leading direct and adjoint solutions after n more half periods (v_p modulo V_x, b_p kills V_x), same normalization as Hp; growth: log of the multiplier"""
    b=h.b; K=h.K; q=h.v[K].copy()
    for r in range(n):
        v=[q.copy()]; lg=0.
        for k in range(K): q=h.S[k]@q; q=q-h.proj(k+1,q)*h.F[k+1]['Vx']; c=np.linalg.norm(np.sqrt(b.Q)*q); q/=c; lg+=np.log(c); v.append(q)
    e=h.B[0].copy()
    for r in range(n):
        B=[None]*(K+1); B[K]=e/np.linalg.norm(e)
        for k in range(K-1,-1,-1): a=h.S[k].T@B[k+1]; V=h.F[k]['Vx']; B[k]=a/np.linalg.norm(a)
        e=B[0]
    q=v[0].copy(); lg=0.                       # multiplier from the pairing with b (kills V_x)
    for k in range(K): q=h.S[k]@q; c=abs(q).max(); q/=c; lg+=np.log(c)
    return v,B,lg+np.log(abs(B[0]@q)/abs(B[0]@v[0]))
if __name__=='__main__':
    for nm in sys.argv[1:]:
        s=Hp(nm,K); print('%s H %.4f N %d'%(nm,s.R.H,s.b.N),'front on C at tau %.3f'%zero_time(s.tau,[f['th'][-1] for f in s.F]),flush=True)
        for k in range(0,K+1,4):
            f=s.F[k]; g=f['rcd']/f['rc']; print('  tau %+6.2f rho_c %.5f g %+.3f k=(1+g)/(1-g) %+.2f theta_C %+.3f a_C %.3f'%(s.tau[k],f['rc'],g,(1+g)/(1-g),f['th'][-1],f['a'][-1]))
