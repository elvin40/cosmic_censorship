"""Random test. Background line s*P (P = random sum of 2-5 pulses, signs random), added Q (another random sum), Q scaled to a fraction q of its own threshold.
s_end(q) = end of the regular interval in s (P scaled so that s_end(0)=1): independent field, and the same field with sign + and -. Also superadditivity W(h1,h2) >= W(h1)+K2(h2) at arrival (s=.9,q=.4), K2 from amplitude 1e-3.
Resumes from indep.jsonl."""
from nf import *
import json,os
def rnd(g):
    c=[]
    for _ in range(g.integers(2,6)): l=g.uniform(.02,.8);c.append((l,l+g.uniform(.12,.4),g.choice([-1,1])*g.uniform(.2,1)))
    return lambda v:sum(a*pulse(v,l,min(r,.98)) for l,r,a in c)
def end(f,v,hi):
    a,b=0.,hi
    while cls(v,f(b))[0]=='R': a=b;b*=1.5
    while b-a>1e-5*b:
        m=(a+b)/2
        if cls(v,f(m))[0]=='R': a=m
        else: b=m
    return a
if __name__=='__main__':
    N=401;v=np.linspace(0,1,N);P='indep.jsonl';done=sum(1 for _ in open(P)) if os.path.exists(P) else 0
    for i in range(done,60):
        g=np.random.default_rng(i);p,q=rnd(g)(v),rnd(g)(v);p=p*end(lambda s:[s*p],v,.2);q=q*end(lambda s:[s*q],v,.2)
        o=dict(i=i,ind=[],plus=[],minus=[])
        for e in (.1,.3,.6):
            o['ind'].append(end(lambda s:[s*p,e*q],v,1.));o['plus'].append(end(lambda s:[s*p+e*q],v,1.));o['minus'].append(end(lambda s:[s*p-e*q],v,1.))
        W=lambda ps:1-np.exp(-cls(v,ps)[1]);k2=W([1e-3*q])*1e6;d=W([.9*p,.4*q])-W([.9*p])-.16*k2;o['super']=float(np.nanmin(d[2:]));o['supmax']=float(np.nanmax(k2))
        open(P,'a').write(json.dumps(o)+'\n')
