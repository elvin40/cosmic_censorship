"""Slow profile near the last ray (q4lim) in the full nonlinear problem: (a) one-cone rate of Delta_c=E-c lambda Flat over a short step, along f=h; (b) (F) and (E) themselves for these data."""
import warnings;warnings.filterwarnings('ignore')
from t5 import *;from q4chk import field
S=100.
for N in (201,401,801):
    v=dn.grid(1.,N,1.,1e-4,.8);h0=field(v,S);h0-=h0[0];s0=thr(v,h0);V=N-1
    for x in (.05,.2,.5,.9):
        h=s0*x*h0;F=h[None];i1=max(2,N//60);D0,D1=Delta(v,h,F,0),Delta(v,h,F,i1)
        q=lambda D,i:(np.exp(-D[0][V,V])*D[1][0,V,V],np.exp(-D[3][V])*D[2][0,V-i,V-i]);a,b=q(D0,0),q(D1,i1);K=D0[0][V,V]
        print(N,'s/s*',x,'K %.4g'%K,'step dE %.4e dFlat %.4e dE-dFlat over dE*K: %.4f'%(a[0]-b[0],a[1]-b[1],((a[0]-b[0])/(a[1]-b[1])-1)/K),'| F ratio %.5f E ratio %.5f'%(a[0]/a[1],2*D0[1][0,V,V]/2/np.expm1(K)),flush=True)
