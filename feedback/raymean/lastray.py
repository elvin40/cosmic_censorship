"""Datum of the adv3 search with the smallest value near threshold: combined inequality and (G) on the last ray on resolved grids (uniform and clustered at the last ray), amplitude x*threshold of each grid."""
import adv,json;from core import *
D=[json.loads(l) for l in open('adv3.jsonl')];d=[d for d in D if d['b']=='log1' and d['x']==.999][0];c=np.array(d['c'])
def cl(N,e=5e-3): t=np.linspace(0,1,N);a=np.arcsinh(1/e);return .4*t+.6*(1-e*np.sinh(a*(1-t)))
for nm,G in (('uniform',lambda N:np.linspace(0,1,N)),('clustered',cl)):
    for N in (321,641,1281):
        v=G(N);v[0]=0;v[-1]=1;g=adv.basis('log1',v)@c;g-=g[0];s=thr(v,g,36)
        for x in (.99,.999):
            n,R,pk=run(v,x*s*g);K,k,T=R[:,-1];m=(R[1]/2-np.expm1(R[0])-R[2])/(R[0]*np.expm1(R[0])+1e-300);q=N//8;j=q+np.argmin(m[q:]);print(nm,N,x,'s* %.7f last ray K %.4f kap/2 %.5g e^K-1 %.5g T %.4g | comb. margin last %.4f, min %.4f at v=%.4f K=%.3g | (G) margin last %.4g'%(s,K,k/2,np.expm1(K),T,m[-1],m[j],v[j],R[0,j],margin(R)[-1]),flush=True)
