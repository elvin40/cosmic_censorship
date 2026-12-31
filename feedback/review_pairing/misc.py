"""k2: formula (6.1) by quadrature against evolution at small amplitude. L: dK[F(h)] >= dK2[F(h)] for F = steps at every level of h, random data of mid.py, last ray, N and 2N."""
from mid import *
def k2():
    for nm,f in (('2w',lambda v:2*v),('osc',lambda v:np.cos(9*v)+v**2),('pulse',lambda v:np.exp(-((v-.35)/.12)**2))):
        for N in (500,1000,2000):
            v=lin(N);m=(v[1:]+v[:-1])/2;h=f(m);a,b=np.minimum.outer(m,m),np.subtract.outer(h,h);Q=.25*np.sum(((1-a)**-2-1)*b*b)/N**2;t=1e-3;print(nm,N,'formula %.6f evolution %.6f'%(Q,allK(v,t*f(v))[2][-1]/t**2),flush=True)
def L(sd):
    g=np.random.default_rng(sd);f=g.choice(FM);x=float(g.choice([.5,.9,.99,.9999]));o=[]
    for N in (300,600):
        v=lin(N);h=rnd(np.random.default_rng(sd+1),v,f);h=h*thr(v,h,1e-10)*x;z=0*v;K,G,_=grad(v,h,z);t=1e-3/np.ptp(h);G0=grad(v,t*h,z)[1]/t;i=np.argsort(-h);A,B=np.cumsum(G[i])[:-1],np.cumsum(G0[i])[:-1];ok=B>1e-3*(B.max());q=np.where(ok,A/np.where(ok,B,1),9);j=int(np.argmin(q));o+=[float(q[j]),float(K),(j+1)/N]
    return sd,str(f),x,o
if __name__=='__main__':
    k2()
    with get_context('fork').Pool(3) as p,open('misc_L.jsonl','w') as fh:
        for r in p.imap_unordered(L,range(1500)): fh.write(json.dumps(r)+'\n');fh.flush()
