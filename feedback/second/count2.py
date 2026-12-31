"""number of modes with lo<=rate<=hi (all frequencies: one full strip of width 2pi/H) = winding number of det M + number of poles. Poles come only from the cone solves: z=1+<a> (periodic part) and z=<a>+i*pi/H. args file K lo hi n"""
import os; os.environ['OMP_NUM_THREADS']=os.environ['VECLIB_MAXIMUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
from modes import *; from multiprocessing import get_context
f,K,lo,hi,n=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5])
s,u=mk_(f,K); t=Two(K,ln=s.ln,xm=s.xm); u,_,_=t.newton(u,verb=False); a=t.info(u)['a']; H=u[-1]
def ph(z):
    """phase of det M and its logarithmic derivative tr(M^-1 M')"""
    M=square(s,mat(s,u,z)); d=1e-5; D=(square(s,mat(s,u,z+d))-square(s,mat(s,u,z-d)))/2/d; return np.linalg.slogdet(M)[0],np.trace(np.linalg.solve(M,D))
def wind(P,Z,tol=.5):
    """closed polygon Z. The phase step of a segment is predicted from the logarithmic derivative (trapezoid) and then corrected by the actual phase; refined until prediction and phase agree within tol and the derivative changes little"""
    Z=list(Z); V=dict(zip(Z,P.map(ph,Z,chunksize=1)))
    def seg(p,q): pr=((V[p][1]+V[q][1])/2*(q-p)).imag; e=np.angle(V[q][0]/V[p][0]*np.exp(-1j*pr)); return pr+e,max(abs(e),abs((V[p][1]-V[q][1])*(q-p))/2)
    for r in range(12):
        L=[(p,q) for p,q in zip(Z,Z[1:]+Z[:1]) if seg(p,q)[1]>tol]
        if not L: break
        M=[(p+q)/2 for p,q in L]; V.update(zip(M,P.map(ph,M,chunksize=1))); D={p:m for (p,q),m in zip(L,M)}; Z=[x for p in Z for x in ([p,D[p]] if p in D else [p])]
    S=[seg(p,q) for p,q in zip(Z,Z[1:]+Z[:1])]; return sum(x[0] for x in S)/2/np.pi,max(x[1] for x in S),len(Z)
if __name__=='__main__':
    w=2*np.pi/H; o0=-.13*w; g=lambda A,B,m:A+(B-A)*np.arange(m)/m
    # points denser near small rates on the horizontal sides
    q=lambda m:lo+(hi-lo)*(np.arange(m)/m)**1.5
    side=q(n); R=np.r_[side+1j*o0,g(hi+1j*o0,hi+1j*(o0+w),n//2),np.r_[side[1:],hi][::-1]+1j*(o0+w),g(lo+1j*(o0+w),lo+1j*o0,n)]
    with get_context('fork').Pool(6) as P:
        W,m,k=wind(P,R); print(f,'K',K,'rates',lo,hi,'winding %.4f largest unexplained phase %.2f points %d'%(W,m,k),flush=True); th=2*np.pi*np.arange(16)/16; np_=0
        for z0 in [1+a]+[(k+1)*a-k+1j*np.pi/H for k in range(3)]:
            if lo+.02<z0.real<hi: c,m2,_=wind(P,z0+.02*np.exp(1j*th)); np_-=c; print('  pole circle at',np.round(z0,4),'winding %.4f largest step %.2f'%(c,m2),flush=True)
        print('  number of modes =','%.4f'%(W+np_),flush=True)
