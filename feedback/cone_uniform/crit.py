"""Largest core constants for which ell>0 on K_N(0,2.2,al,be), against the mode. delta 0.9."""
from env import *
S=prep(list('2345'))
for kj in (1,2):
    for k in '2345':
        f=lambda K:minell(S[k],.9,kj,'N',1,K); g=lambda h,lo,hi:(lambda F:F(F,lo,hi,22))(lambda F,a,b,n:a if n==0 else (F(F,(a+b)/2,b,n-1) if f(h((a+b)/2))>0 else F(F,a,(a+b)/2,n-1)))
        print('kap %.1f sol %s mode al %.2f be %.2f M %.2f | critical al (be=5) %.2f ; critical be (al=-3.5) %.2f ; critical M (al=-3.5,be=5) %.2f'%(KA[kj],k,*bounds(S[k],.9,kj,'N',1)[[2,3,1]],g(lambda a:(0,2.2,-a,5.),0,40),g(lambda a:(0,2.2,-3.5,a),1,40),g(lambda a:(0,a,-3.5,5.),1,60)),flush=True)
