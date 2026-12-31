"""Order of gamma at each possible resonance lam = 1-q(i+kappa j) in (0,1), rough K: (lam-pole)*gamma on both sides."""
from evans import gamma,params
for K in (.21,.27,.31,.4,.45):
    q,ka=params(K)
    P=sorted({round(1-q*i-K*j,12):(i,j) for i in range(3) for j in range(12) if 1e-9<1-q*i-K*j<1}.items(),reverse=True)
    for p,ij in P:
        e=1e-5;G=gamma(K,[p-e,p+e],5.,8.)[0]; print('K %.2f pole %.4f (i,j)=%s  -e*gamma(p-e) %+.6e  e*gamma(p+e) %+.6e'%(K,p,ij,-e*G[0],e*G[1]),flush=True)
