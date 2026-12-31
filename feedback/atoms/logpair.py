"""Two explicit dispersing data h1,h2 (all rays up to V=1.3 arrive) with K(y,V;mean) > mean of K(y,V;h_i). Data: h = x*(log profile, d=1e-8, rho=.005) + z*exp(-((v-1)/.05)^2). Also the first-cone value K_y(0,V)=(g-gbar)/V by adaptive quadrature-free fine trapezoid in log v (independent of the evolution code)."""
from logdata import *
d,rho=1e-8,.005
def Ky0(x,z,q=2000):
    v=np.r_[0,np.geomspace(1e-13,.7,q*30),np.linspace(.7,1.3,40*q)[1:]];h1,h2=data(v,d,rho);h=x*h1+z*h2;w=np.diff(v);I=np.r_[0,np.cumsum((h[1:]+h[:-1])/2*w)];t=h-np.r_[h[0],I[1:]/v[1:]];s=np.r_[0,t[1:]**2/v[1:]];g=np.exp(np.r_[0,np.cumsum((s[1:]+s[:-1])/2*w)]);return (g[-1]-((g[1:]+g[:-1])/2*w).sum()/v[-1])/v[-1]
best=None
for q in (20,40,80):
    v=grid(d,q);h1,h2=data(v,d,rho)
    if best is None:
        l=lambda z:quants(v,z*h2)['L'][0,-1];o=[]
        for x in (.28,.32,.36):
            for z0 in (.4,.7,1.):
                for a in (.03,.06):
                    for b in (.03,.06,.1,.2): A,B,C=[Ky0(x*(1+s*a),z0*(1-s*b),60) for s in (1,-1,0)];o.append(((A+B-2*C)/C,x,z0,a,b))
        best=min(o);print('best',best)
    _,x,z0,a,b=best;D=[(x*(1+a),z0*(1-b)),(x*(1-a),z0*(1+b)),(x,z0)];Q=[quants(v,s*h1+z*h2) for s,z in D];print('N',len(v),'data (x,z):',[tuple(round(t,6) for t in q) for q in D],'outcome codes',[dn.run(v,s*h1+z*h2)[0] for s,z in D],'sup mu',[round(float(1-np.exp(-np.nanmax(k['-log om']))),4) for k in Q])
    for y in (1e-8,1e-7,1e-6,1e-5,1e-3): i=int(np.searchsorted(v,y));k=[p['K'][i,-1] for p in Q];r=[-p['-r'][i,-1] for p in Q];s=[np.trapezoid(-np.expm1(-np.nan_to_num(p['K'][i,i:])),v[i:]) for p in Q];print('   y=%.3g K: %.6e %.6e midpoint %.6e, (K1+K2-2Km)/Km %.2e | v-y-r: %.2e, sqrt: %.2e'%(v[i],*k,(k[0]+k[1]-2*k[2])/k[2],(s[0]+s[1]-2*s[2])/s[2],(s[0]**.5+s[1]**.5-2*s[2]**.5)/s[2]**.5))
    print('   K(V,V) second difference/K %.2e'%((Q[0]['K'][-1,-1]+Q[1]['K'][-1,-1])/Q[2]['K'][-1,-1]-2),flush=True)
for q in (500,2000,8000): k=[Ky0(s,z,q) for s,z in D];print('K_y(0,V) direct, q',q,k,'(sum-2mid)/mid %.4e'%((k[0]+k[1]-2*k[2])/k[2]))
