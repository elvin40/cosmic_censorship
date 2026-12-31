"""Second codes. a: smallest quartic-order margin (alt2) with dn.py and red.py. c: random pairs of mid.py with red.py (central time, adaptive step): midpoint outcome and gaps."""
from mid import *;import os
sys.path[:0]=[FB+'review_scan',FB+'redshift'];import dn,red
def a():
    z=np.load('alt2_1_400_0.003.npz');v0=two(400,.5,.003,2.5)
    for N in (1200,):
        v=two(N,.5,.003,2.5);h=CS(v0,z['h'])(v);d=CS(v0,z['d'])(v);h=h/np.ptp(h);d=d/np.ptp(d)
        for nm,F in (('dn',lambda q:dn.run(v,q)[2][-1]),('red',lambda q:red.q(np.r_[v[1:],1+(v[-1]-v[-2])*np.arange(1,13)],np.r_[q[1:],q[-1]+(q[-1]-q[-2])*np.arange(1,13)])[6][len(v)-2])):
            o=[]
            for A in (.15,.3):
                t=.05*A;K=lambda q:F(q-q[-1]);w=(K(.002*d))/.002**2;K0=K(A*h);o.append('K %.5f: %.4f'%(K0,((K(A*h+t*d)+K(A*h-t*d)-2*K0)/(2*t*t*w)-1)/K0))
            print('quartic minimum',nm,N,o,flush=True)
def c(sd):
    g=np.random.default_rng(sd);v=lin(500);r=v[1:]
    def th(h):
        f=lambda a:red.q(r,a*h)[0]!=0;hi=.02/np.ptp(h)
        while not f(hi): hi*=1.15
        lo=hi/1.15
        while hi-lo>1e-7*hi: m=(lo+hi)/2;lo,hi=(lo,m) if f(m) else (m,hi)
        return lo
    f1,f2=g.choice(FM,2);h1,h2=[(lambda h:h*th(h))(rnd(g,v,f)[1:]) for f in (f1,f2)]
    if g.random()<.5: h2=-h2
    T=th((h1+h2)/2);o=[]
    for nm,A,B in (('far',.999*h1,.999*h2),('near',.99*h1+.005*(h2-h1),.99*h1-.005*(h2-h1))):
        x,y,m=[red.q(r,q) for q in (A,B,(A+B)/2)];j=slice(30,-5);d=(A-B)/2;t=1e-2/np.ptp(d);W=red.q(r,t*d)[6]/t**2
        if x[0] or y[0]: continue
        q=(((x[6]+y[6])/2-m[6])/W)[j];e=((np.exp(-m[6])-(np.exp(-x[6])+np.exp(-y[6]))/2)/W)[j];o.append((nm,int(m[0]),float(np.nanmin(q)),float(np.nanmin(e))))
    return sd,str(f1),str(f2),T,o
if __name__=='__main__':
    if sys.argv[1]=='a': a()
    else:
        F='confirm.jsonl';dn_={json.loads(l)[0] for l in open(F)} if os.path.exists(F) else set()
        with get_context('fork').Pool(4) as p,open(F,'a') as fh:
            for r in p.imap_unordered(c,[s for s in range(20000,20400) if s not in dn_]): fh.write(json.dumps(r)+'\n');fh.flush()
