"""Zero-pole pair of gamma at lambda=1-K near a smooth interior K_n.
Formula: d(lam-(1-K))/dK = -[2K/(1+K)] lam0^kappa c'(K) gamma(1+K)/gamma(1-K). Direct: zero of gamma at K_n +- h."""
import json,numpy as np
from evans import gamma,params,interior,match
Z=json.load(open('../counting/smooth_zeros.json')); M=8.;l1=5.
def cof(K): w1,p1,_,_=interior(K,[1.],l1,6000); return match(K,w1,p1,M)[1]
for n in range(4):
    K=float(Z[str(n)])
    if n==0:K=1/3
    q,ka=params(K); G,c,l0,res=gamma(K,[1+K,1-K],l1,M,smooth=True); h=2e-5
    cp=(cof(K+h)-cof(K-h))/(2*h); s=-2*K/(1+K)*l0**ka*cp*G[0]/G[1]; out=[]
    for k in (4e-4,-4e-4):
        d=s*k; f=lambda e:gamma(K+k,[1-K-k+e],l1,M)[0][0]
        a,b=.7*d,1.3*d; fa,fb=f(a),f(b)
        for _ in range(12):
            e=b-fb*(b-a)/(fb-fa); a,fa,b,fb=b,fb,e,f(e)
            if abs(b-a)<1e-12:break
        out.append(b/k)
    print(n,'K %.8f gamma(1+K) %+.5f gamma(1-K) %+.5f c\' %.5f | formula %.5f | direct %.5f %.5f mean %.5f'%(K,*G,cp,s,*out,np.mean(out)),flush=True)
