"""Essential norm of P^k on L2: singular values of the ray matrix beyond a few finite-rank ones, against sup over rays of (local factor)*sqrt(stretch). Cone value: exp((<a>+(1-<a>)/2)H)."""
from rcommon import *
B,S=bgrun(TAGS[0],128,Tend=TX[0]+3*HE+.4); K=spectral(B,S,TX[0],64)
o=K['o']
for k in (1,2,3):
    for N in (500,1000):
        X,x,Pr,lo=rays(K,B,N,sign=(-1)**k,Tlen=k*HE); L0,L1=np.linalg.cholesky(mass(X)).T,np.linalg.cholesky(mass(x)).T; s=np.linalg.svd(L1@Pr@np.linalg.inv(L0),compute_uv=False)
        # local factor: response at a ray to a one-cell bump on that ray (integral terms are O(1/N))
        c=np.diag(Pr[:,lo:])*(-1)**k; st=np.gradient(x,X[lo:]); w=c*np.sqrt(st); print('P^%d rays %d: local factor c at cone %.3f (rate %.4f), c*sqrt(stretch) at cone %.3f (%.3f per half echo, rate %.4f), sup over rays %.2f (%.2f per half echo); singular values no. 1,2,3,5,10,20,40: %s'%(k,N,c[-1],np.log(c[-1])/k/HE,w[-1],w[-1]**(1/k),np.log(w[-1])/k/HE,w[2:].max(),w[2:].max()**(1/k),np.round(s[[0,1,2,4,9,19,39]],2)),flush=True)
