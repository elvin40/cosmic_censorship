"""Self-similar interiors: trial-function criterion. Q[f]=int G^2 f'^2+(G^2)' f^2 dxi, f=e^{xi-xi0} below xi0, 1 above:
Q=G_inf^2-int^{xi0} G^2 e^{2(xi-xi0)}. Ratio R(K)=max_xi0 int.../G_inf^2 >1 => a rate above 1. Also the trial function X of the amplitude perturbation."""
import sys; sys.path.insert(0,'../counting'); sys.dont_write_bytecode=True
from css_count import *
def G2(K,n=60000,L=60.):
    q=1-K; y=solve(K,0.,L,dense=True); l=np.unique(np.r_[np.geomspace(1.01e-4,1,n//4),np.linspace(1,L,n)]); p,w,lR=np.exp(y.sol(l)[0]),y.sol(l)[1],y.sol(l)[2]
    return l,p,w,lR,np.exp(lR)*(w*(1+2*q*p)-K)/(w+K),y.sol(l)[3]*1
def ratio(K,b=1.):
    l,p,w,lR,G,g0=G2(K); q=1-K; xi=l/(2*q); E=np.exp(2*xi*b-2*b*xi[-1]*0) if 0 else None
    # I(xi0)=int G^2 (2b-b^2) e^{2b(xi-xi0)}; recursion
    I=np.zeros(len(l)); 
    for i in range(1,len(l)):
        d=xi[i]-xi[i-1]; e=np.exp(-2*b*d); I[i]=I[i-1]*e+(2*b-b*b)*d/2*(G[i-1]**2*e+G[i]**2)
    j=I.argmax(); return I[j]/G[-1]**2,xi[j],l[j],np.exp(lR[j]-lR[-1]),G.max()**2/G[-1]**2,xi[G.argmax()],p[j],w[j]
if __name__=='__main__':
    for K in (1/3,.5,.52,.534,.55,.5761319757,.62,.6667,.6968790018,.7655895725,.8093510178,.8395110413,.8615061528,.8782358640,.92,.95,.97,.98):
        print('K %.4f'%K,'b=1: ratio %.4f xi0 %.3f l0 %.3f x0 %.3f maxG2/Ginf2 %.3f at xi %.3f p0 %.3f w0 %.3f'%ratio(K),'| b=.7 ratio %.4f, .5: %.4f'%(ratio(K,.7)[0],ratio(K,.5)[0]),flush=True)
