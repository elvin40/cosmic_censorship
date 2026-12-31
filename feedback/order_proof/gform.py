"""Check of the final form of G_f (ORDER_PROOF 6.3, code q4min.red) against the definition (q4.rate)."""
import warnings;warnings.filterwarnings('ignore')
import q4,q4min;from q4 import *
P=((lambda r:np.cos(5*r),lambda r:np.sin(3*r)),(lambda r:r*r,lambda r:np.exp(-20*(r-.5)**2)),(lambda r:np.exp(-(r/.1)**2),lambda r:r))
r=np.linspace(0,1,1601)
for f,h in P:
    o=[]
    for n in (150,300,600):
        S=q4min.setup(1e-3,1e4,n);x=S[0];Z=[]
        for g in (f,h):
            q=np.linspace(0,1,40001);G=ct(g(q),q,initial=0);c=G[-1];t=x/(1+x);Z.append(-((np.interp(t,q,G)-c*t)/t))
        d=S[2];xm=S[1];A,B=[S[5](z) for z in Z];mx=np.maximum.outer(xm,xm)
        # z near x=inf from the tail integral
        o.append(q4min.red(Z[0],Z[1],S))
    print('definition %.6f'%q4.rate(f(r),h(r),r),'final form',o)
