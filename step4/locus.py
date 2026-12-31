"""Is the rate near 1-K a real perturbation? Print the eigenvector: total P (scalar) and Q (shear) for eta = 1, at x/xc = .1,.3,.5,.7,.9.
Artifact would be P = Q = 0. Control K = 1/3 (smooth background): P and Q must vanish."""
import pinned as pp
from modes import *
src=open('pinned.py').read().replace('return sl.eigvals(A)','w,V=sl.eig(A); j=np.argmin(abs(w-(1-K))); v=(V[:,j]/V[-1,j]).real; return w[j],x/xc,v[:N]+a*T,v[N:2*N]').split("if __name__")[0]
ns={}; exec(src,ns)
for K in (.05,.1,.2,.3,1/3):
    for N in (32,64,96):
        w,x,P,Q=ns['pinned'](K,2,N); f=lambda F:np.round(np.interp([.1,.3,.5,.7,.9],x[::-1],F[::-1]),4)
        print(f'K={K:.3f} N={N} rate {w.real:.5f} 1-K {1-K:.5f} P',f(P),'Q',f(Q))
print('Excitation by smooth data with the rough cone not displaced at the start (eta=0, P and Q random cubics, sup norm 1): coefficient of the growing mode, normalized to eta=1')
src2=open('pinned.py').read().replace('return sl.eigvals(A)','w,V=sl.eig(A); j=np.argmin(abs(w-(1-K))); W=np.linalg.inv(V)*1; return x/xc,(W[j]*V[-1,j])').split("if __name__")[0]
ns2={}; exec(src2,ns2); rng=np.random.default_rng(0); R=rng.normal(size=(5,8))
for K in (.05,.1,.2,.3,1/3):
    for N in (32,64):
        x,W=ns2['pinned'](K,2,N); out=[]
        for r in R:
            p=np.polyval(r[:4],2*x-1); q=np.polyval(r[4:],2*x-1); m=max(abs(p).max(),abs(q).max()); out.append((W@np.concatenate([p/m,q/m,[0]])).real)
        print(f'K={K:.3f} N={N}',np.round(out,3))
