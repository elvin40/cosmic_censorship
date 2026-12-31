"""Families of smooth data h = d_r(r phi) on the first cone, label = area radius. shape(k) -> dict of parameters, fam(q) -> (p,v)->h (array, or stack of 2 for a complex field), start grid focus or None, amplitude interval."""
import numpy as np
P=lambda v,c,w:np.exp(-((v-c)/w)**2)+np.exp(-((v+c)/w)**2)
cut=lambda v,a:.5*np.tanh(3*(1+v/a))+.5*np.tanh(3*(1-v/a))
def rng(k,s): return np.random.default_rng(1000*s+k)
def twobump(k):
    r=rng(k,1);q=dict(w1=float(r.uniform(.15,.5)),c1=float(r.uniform(.3,1.2)),w2=float(r.uniform(.15,1.)),c2=float(r.uniform(1.2,5.)),a=float(r.choice([-1,1])*np.exp(r.uniform(-1.2,1.2))))
    return q,lambda v,p:p*(P(v,q['c1'],q['w1'])+q['a']*P(v,q['c2'],q['w2'])),None,(.05,5)
def tail(k):
    r=rng(k,2);q=dict(s=float(r.uniform(0,1.5)),om=float(r.uniform(0,6)),ph=float(r.uniform(0,6.28)),e=float(r.uniform(.05,.5)))
    return q,lambda v,p:p*(1+(v/q['e'])**2)**(-q['s']/2)*np.cos(.5*q['om']*np.log1p((v/q['e'])**2)+q['ph'])*cut(v,6.),(0.,.05),(.05,5)
def cascade(k):
    """inner pulse near its own threshold (relative distance d1 < 0: it disperses), outer pulse p arrives later. p*_inner is found first (search.py: key 'inner')"""
    r=rng(k,3);q=dict(d1=-float(10**r.uniform(-9,-1)),w1=float(r.uniform(.03,.1)),c2=float(r.uniform(.8,3.)),w2=float(r.uniform(.1,.6)))
    f=lambda v,A:A*P(v,3*q['w1'],q['w1']);q['A']=None
    return q,lambda v,p:f(v,q['A'])+p*P(v,q['c2'],q['w2']),(.3,.02),(-3,3)
def plateau(k):
    r=rng(k,4);q=dict(rho=float(10**r.uniform(-3,-1)),rc=float(r.uniform(.5,4)),b=float(r.uniform(-.5,.5)))
    def h(v,p): x=(v/q['rho'])**2;return p*(.5*np.log1p(x)+x/(1+x)+q['b']*P(v,q['rc']/3,q['rc']/6))*cut(v,q['rc'])+p*(1-cut(v,q['rc']))*(.5*np.log1p((q['rc']/q['rho'])**2)+1)
    return q,h,(0.,.02),(.2,2.5)
def feed(k):
    """continuous feeding: log-periodic or logarithmic profile that accumulates at v=1, smoothed at eps"""
    r=rng(k,5);q=dict(eps=float(10**r.uniform(-7,-2)),om=float(r.choice([0,1])*r.uniform(1,6)),ph=float(r.uniform(0,6.28)),pw=float(r.uniform(0,.4)))
    def h(v,p): y=(1-v)**2+q['eps']**2;L=.5*np.log(y);return p*(y**(q['pw']/2)*np.cos(q['om']*L+q['ph']) if q['om'] else L)*cut(v,3.)
    return q,h,(1.,.01),(.05,5)
def packets(k):
    r=rng(k,6);m=7;a=r.normal(size=m);c=r.uniform(0,3.5,m);w=np.exp(r.uniform(np.log(.1),np.log(1.2),m));o=r.uniform(0,8,m);f=r.uniform(0,6.3,m)
    G=lambda v,i:np.exp(-((v-c[i])/w[i])**2)*np.cos(o[i]*(v-c[i])+f[i])+np.exp(-((v+c[i])/w[i])**2)*np.cos(o[i]*(-v-c[i])+f[i])
    return dict(m=m),lambda v,p:p*sum(a[i]*G(v,i) for i in range(m)),None,(.05,5)
def chirp(k):
    """log-periodic data about v=1 with the frequency of the echoing solution: many scales at once"""
    r=rng(k,7);n=int(r.integers(3,8));a=r.normal(size=n);s=float(r.uniform(.3,.7))
    return dict(n=n,s=s),lambda v,p:p*sum(a[i]*np.exp(-((v-(1-s**(i+1)))/(.35*s**(i+1)*(1-s)/.5))**2) for i in range(n)),(1.,.02),(.05,8)
def ctwo(k):
    q,h,_,_=twobump(k);r=rng(k,8);t,om=float(r.uniform(0,6.28)),float(r.uniform(-6,6));q.update(t=t,om=om)
    return q,lambda v,p:p*np.stack([P(v,q['c1'],q['w1'])+q['a']*np.cos(t+om*(v-q['c2']))*P(v,q['c2'],q['w2']),q['a']*np.sin(t+om*(v-q['c2']))*P(v,q['c2'],q['w2'])]),None,(.05,5)
def crot(k):
    """rotating wave: charge density from the start, phase linear or logarithmic"""
    r=rng(k,9);q=dict(om=float(r.uniform(.5,8)),c=float(r.uniform(.3,1.5)),w=float(r.uniform(.2,.8)),lg=int(r.integers(0,2)),el=float(r.uniform(.2,1)))
    def h(v,p): th=q['om']*(np.log(1.2-0.999*np.tanh(v/1.2)) if q['lg'] else v);e=p*(P(v,q['c'],q['w'])+.3*np.exp(-(v/2)**2));return np.stack([e*np.cos(th),q['el']*e*np.sin(th)])
    return q,h,None,(.05,5)
ALL=dict(twobump=twobump,tail=tail,cascade=cascade,plateau=plateau,feed=feed,packets=packets,chirp=chirp,ctwo=ctwo,crot=crot)
