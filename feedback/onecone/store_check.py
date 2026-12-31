# numeric sanity of store.py: scaled state equations, KK, generators >= 0, on random profiles
import numpy as np,jax.numpy as jnp
from core import *;import store as S
def states(t,ga):
    q=allq(jnp.array(t),jnp.array(ga));T=t[-1];Jl=float(q['J'][-1]);bo=np.array(q['B'])/t**2
    st=dict(g=t*ga,J=q['J'],b=q['B']/t,e=t*q['e'],m=q['N']/t,t=q['S1'],q=q['S2']/t,n=q['n'],R=t**2*(tail(q['Pp']/t,t)+Jl**2/(2*T*T)),w=t*(tail(jnp.array(bo**2),t)+Jl**2/T))
    return {a:np.array(b) for a,b in st.items()},q
ev=lambda p,st:sum(x*np.prod([st[c]**a[i] for i,c in enumerate(S.VN) if a[i]] or [1.],axis=0) for a,x in p.items())
if __name__=='__main__':
    rng=np.random.default_rng(0);t=np.geomspace(1e-7,1e4,40000)
    for k in range(3):
        ga=sum(rng.standard_normal()*np.exp(-((np.log(t)-rng.uniform(-6,3))/rng.uniform(.4,2))**2) for _ in range(5))/(1+t)**1.5
        st,q=states(t,ga)
        print('KK err',np.max(np.abs(sum(ev(S.KK[l],st)/t**l for l in range(3))-np.array(KK(q))))/np.max(np.abs(KK(q))),[float((ev(h,st)/(ev(S.P(e=1,JJ=1,n=1,t=1),st)+1e-30)).min().round(5)) for h in S.gens()])
        for v in 'Jbemtqn'+'Rw':
            d=np.gradient(st[v],np.log(t));print(v,'%.1e'%(np.max(np.abs(d-ev(S.dot[v],st))[100:-100])/np.max(np.abs(d))),end=' ')
        print()
