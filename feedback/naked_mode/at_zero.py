"""Test: gamma(0;K) = -2(1+K) lam0^(kappa+1) c(K)/(1-K) for rough K, and rate crossing zero at K_n with speed 1/(1-K_n)."""
import json,numpy as np
from evans import gamma,params
Z=json.load(open('../counting/smooth_zeros.json'))
for K in (.15,.27,.31,.37,.42,.47,.55,.62,.68,.74):
    q,ka=params(K); G,c,l0,res=gamma(K,[1e-4,-1e-4],5.,8.); r=-2*(1+K)*l0**(ka+1)*c/q
    print('K %.2f c %+.4e gamma(0) %+.7f formula %+.7f ratio %.7f'%(K,c,G.mean(),r,G.mean()/r),flush=True)
for n in (0,1,2):
    K0=1/3 if n==0 else float(Z[str(n)])
    for h in (2e-4,-2e-4):
        e=h/(1-K0); a,b=.8*e,1.2*e; f=lambda x:gamma(K0+h,[x],5.,8.)[0][0]; fa,fb=f(a),f(b)
        for _ in range(8):
            x=b-fb*(b-a)/(fb-fa);a,fa,b,fb=b,fb,x,f(x)
            if abs(b-a)<1e-11:break
        print('n',n,'dK %+.0e rate %+.6e speed %.5f predicted %.5f'%(h,b,b/h,1/(1-K0)),flush=True)
