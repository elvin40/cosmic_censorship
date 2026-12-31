"""Short final checks. (a) non-finite stops of dn.py/ev.py above s* on the 3 lines of bad.py: peak of mu before the stop. (b) dispersal at 0.9, 0.99, 0.999, 0.9999 s* on a domain 1.5 times larger with twice the ray density, on 40 lines of 40 curves."""
import json,glob,re,numpy as np,fold
from multiprocessing import get_context
from check import EvPlane
def a(z):
    nm,al,cl,N=z;R,f1,f2=fold.sets('two')[nm];Q=(EvPlane if cl=='ev' else fold.Plane)(R,f1,f2,N);s=Q.thr(al,1.39,1e-13)[0];d=np.logspace(-8,-3,120);o=[Q.run(s*(1+x)*Q.h(al)) for x in d]
    lo=[(x,round(q[4],3)) for x,q in zip(d,o) if q[0]==9 and q[4]<.9];nine=[x for x,q in zip(d,o) if q[0]==9];return nm,cl,N,'non-finite',len(nine),'largest distance %.1e'%max(nine+[0]),'with peak mu<0.9:',len(lo),'largest distance %.1e'%max([x for x,_ in lo]+[0])
def b(F):
    d=json.load(open(F));st=d['name'].split('_')[0];st='two' if st=='in' else st;R,f1,f2=fold.sets(st)[d['name']];k=np.random.default_rng(len(d['T'])).integers(len(d['T']));al,s=d['T'][k][:2]
    P=fold.Plane(R,f1,f2,400);W=fold.Plane(R*1.5,f1,f2,1200)
    # same amplitudes as on the small domain: normalize the large-domain profiles by the small-domain ones
    i=np.argmax(abs(P.b1));j=np.argmax(abs(P.b2));W.b1*=P.b1[i]/np.interp(P.v[i],W.v,W.b1);W.b2*=P.b2[j]/np.interp(P.v[j],W.v,W.b2)
    t=W.thr(al,s,1e-9)[0];return d['name'],round(al,4),'s* 400 %.6f, larger domain %.6f'%(s,t),'outcomes at .9,.99,.999,.9999 of s*:',[W.run(t*x*W.h(al))[0] for x in(.9,.99,.999,.9999)],float(t/s-1)
if __name__=='__main__':
    L=[('two_5_0.15',2.3645039800000003),('two_6.5_0.6',.7757866677660168),('two_6.5_0.15',2.365316337223398)]
    with get_context('fork').Pool(10) as p:
        for r in p.imap(a,[(n,x,c,N) for n,x in L for c in('dn','ev') for N in(800,1600)]): print(*r,flush=True)
        r=p.map(b,sorted(glob.glob('out/*_400.json'))[::2]);print('lines',len(r),'not dispersing',[q for q in r if any(q[4])],'threshold change min/max',min(q[5] for q in r),max(q[5] for q in r));[print(*q) for q in sorted(r,key=lambda q:-abs(q[5]))[:6]]
