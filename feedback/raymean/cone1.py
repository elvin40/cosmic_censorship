"""Theorem 6 checks: (i) on random step functions, g_v log(mean g) >= mean(g log g), g=e^L nondecreasing from 1; (ii) first-cone value of the inequality for the data P, Q (lines through zero), at all v; (iii) P0 >= K+T for many runs = split.log column P0-K-T."""
import numpy as np,sys;sys.path.insert(1,'../localv');from lab import grid;from gauss import pieces;from cexpar import P,Q
rng=np.random.default_rng(0);m=9
for _ in range(200000):
    n=rng.integers(2,7);g=np.sort(np.exp(rng.uniform(0,rng.choice([.1,1,10,40]),n)));g[0]=1;p=rng.dirichlet(np.ones(n)*rng.choice([.1,1]));M=p@g;m=min(m,(g[-1]*np.log(M)-p@(g*np.log(g)))/(g[-1]*np.log(g[-1])+1e-300))
print('random minimum (relative)',m)
for nm,p in (('P',P),('Q',Q)):
    for w in (1,p['db']):
        v=grid(4001,p['eps'],((p['c'],.003),),1e-3);a,b,_,_=pieces(v,p);t=p['x']*a+p['B']*w*b;x=np.log(v[1:]);L=np.r_[0,np.cumsum((t[2:]**2+t[1:-1]**2)/2*np.diff(x))];L=np.r_[0,L+t[1]**2/2]
        for s in (.3,1.):
            l=s*s*L;d=np.diff(v);c=lambda f:np.r_[1e-300,np.cumsum(d*(f[1:]+f[:-1])/2)]/np.r_[1,v[1:]]
            G=np.exp(l-l[-1]);Mg=[];res=9
            for j in range(200,len(v),50):
                e=np.exp(l[:j+1]-l[j]);dd=d[:j]/v[j];mn=lambda f:np.sum(dd*(f[1:]+f[:-1])/2);mg=mn(e);lhs=l[j]-mn(e*l[:j+1]);rhs=1*(l[j]-l[j]-np.log(mg)) ;val=(l[j]+np.log(mg))-mn(e*l[:j+1]);res=min(res,val/(lhs+1e-300))
            print(nm,'direction' if w!=1 else 'data','s',s,'L0',l[-1],'min over v of (first-cone gap)/(kap/2 part)',res)
