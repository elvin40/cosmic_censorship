"""Initial data families."""
import numpy as np,sys
sys.path.insert(0,'../exit_echo')
g=lambda v,c,w:np.exp(-((v-c)/w)**2)
_c={}
def css(n):
    """smooth self-similar cone K_n: h(x), x=r/r_C, polynomial fit valid to x=1.04"""
    if n in _c: return _c[n]
    import ss_spectrum as q; k2=(1/3,.5761319757,.6968790018,.7655895725)[n]; H,k,o,it,res=q.solve(k2**.5,40+12*(n>0)); x,D,I,A=o; th,_,gg,gb=q.fields(H,o); from scipy.optimize import brentq
    p=np.polynomial.chebyshev.Chebyshev.fit(x,H,len(x)-1); b=np.polynomial.chebyshev.Chebyshev.fit(x,gb,len(x)-1); xc=brentq(lambda y:b(y)/2-y,x[-1]/1.08,x[-1]); _c[n]=(lambda y:p(np.asarray(y)*xc)-p(0),x[-1]/xc); return _c[n]
def family(name,k):
    r=np.random.default_rng([k,sum(map(ord,name))])
    if name=='rand':       # 1-6 packets, 1.02 to 10 times a rough collapse amplitude (decided in run.py)
        m=int(r.integers(1,7)); a=r.normal(size=m); c=r.uniform(0,3.5,m); w=np.exp(r.uniform(np.log(.2),np.log(1.2),m)); q=r.uniform(0,5,m); p=r.uniform(0,6.3,m)
        return lambda v:sum(a[i]*(g(v,c[i],w[i])*np.cos(q[i]*(v-c[i])+p[i])+g(-v,c[i],w[i])*np.cos(q[i]*(-v-c[i])+p[i])) for i in range(m)),6.,[],float(np.exp(r.uniform(np.log(1.02),np.log(10))))
    if name=='near':       # near threshold: approach to and departure from echoing solution 1
        f,R,cs,_=family('rand',10**6+k); return f,R,cs,1+10**-float(r.uniform(2,9))
    if name=='scales':     # small subcritical cores at radii down to 1e-5 plus an outer supercritical pulse
        m=int(r.integers(1,4)); c=np.sort(10**r.uniform(-5,-1,m)); a=r.uniform(-.9,.9,m)*1.1; s=r.uniform(.25,.5,m); C=1+r.uniform(0,1); W=r.uniform(.2,.5)
        return lambda v:g(v,C,W)+0*v,4.,[(0.,c[0]/3,.6)],float(np.exp(r.uniform(np.log(1.05),np.log(3)))),lambda v:sum(a[i]*(v/c[i])*np.exp(-(v/c[i]-1)**2/(2*s[i]**2)) for i in range(m))
