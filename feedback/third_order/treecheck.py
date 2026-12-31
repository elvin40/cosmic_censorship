"""Statistics: C_N against (-1)^N 2i kT d_i^4/prod(d)^2 * Trees/K^2 for N=2,3,4; error relative to condition scale."""
from cubic import *
rng=np.random.default_rng(11)
for N,n in ((2,300),(3,300),(4,60)):
    r=[];zero=[]
    while len(r)<n:
        h=np.ones(N,int);h[rng.integers(N)]=-1;h*=rng.choice([1,-1])
        for hs,store in ((h,1),(np.ones(N,int),0)):
            th=rng.uniform(.3,2.6,N);f=rng.uniform(0,6.28,N);sg=rng.choice([1,-1],N);rho=rng.uniform(.5,2,N)
            rho[-1]=-sum(sg[i]*rho[i]*(1-np.cos(th[i])) for i in range(N-1))/(sg[-1]*(1-np.cos(th[-1])))
            if not .2<rho[-1]<6: break
            ps,es=zip(*[wv(rho[i],th[i],f[i],sg[i],hs[i]) for i in range(N)]);al,k,H,inv,R=solve(ps,[np.outer(e,e) for e in es]);c=rate(al,k,H,inv)
            if not store: zero.append(abs(c));continue
            d,z,hel,ph=tree(ps,es);maj=np.sign(sum(hel)) if N>2 else hel[1];i=[j for j in range(N) if hel[j]!=maj][0]
            zz=z.conj() if maj>0 else z
            # majority helicity decides whether z or its conjugate enters
            W=np.array([[0 if a==b else d[a]*d[b]*(zz[a]-zz[b]).conj()/(zz[a]-zz[b]) for b in range(N)] for a in range(N)])
            T=np.linalg.det((np.diag(W.sum(1))-W)[1:,1:]);K=(d*zz).sum()
            q=[c/(k[-1][0]*d[i]**4/np.prod(d)**2*T/KK**2*ph)/(2j*(-1)**N)-1 for KK in(K,K.conj())];r.append([abs(x) for x in q])
    r=np.array(r);print("N",N,"median/95%% error with K: %.1e %.1e ; with conj K: %.1e %.1e"%(*np.quantile(r[:,0],[.5,.95]),*np.quantile(r[:,1],[.5,.95])),"max|C| equal helicities %.1e"%max(zero))
