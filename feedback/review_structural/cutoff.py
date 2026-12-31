"""Why does the margin at T=4.60 and 4.00 (family 2) change at degree 48? Vary singular-value cutoff, nodes and time step; compare with the author's cutoff (3e-5 on singular values)."""
from rs import *; import lib
CS=np.arange(.3,.9,.04); TS=np.geomspace(20,20000,60)
B,S=bgrun(TAGS[0],128,Tend=7.8)
for T in (4.6,5.05):
    for M,d in ((64,24),(96,48),(128,48),(128,64)):
        K=kit(B,S,T,M); o=K['o']; h1=-state(B,S,K['T']+HE,M)[1]; s=np.linalg.svd(rm(factor(o,W),hu_(o,K['h']),np.polynomial.chebyshev.chebvander(2*o.x-1,d)[:,1:]),compute_uv=False)
        a,l,Y,X,e=setup(o,K['P'],K['h'],h1,d); G=np.linalg.norm(Y,axis=0)
        print('T %.2f M %d deg %d'%(K['T'],M,d),'sv ratio min %.1e'%(s[-1]/s[0]),'dim',len(a),'image norms of the weakest 3 directions',np.round(G[-3:],1),text(cone(a,l,Y,CS,TS)),'translation multiplier err %.1e'%(np.linalg.norm(K['P']@hu_(o,K['h'])/np.exp(HE)-hu_(o,h1)*1)/np.linalg.norm(hu_(o,h1))),flush=True)
