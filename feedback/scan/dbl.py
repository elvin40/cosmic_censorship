"""SCAN.md 1.8: threshold b*(s) of the outer pulse for s below the threshold s_i of the inner pulse. phi=s G(1,.3)+sg*b G(c,w) (amplitudes not normalized). Usage: dbl.py c w sg N -> dbl_*.csv"""
import csv,os,sys
from multiprocessing import get_context
from ev import *
c,w=float(sys.argv[1]),float(sys.argv[2]);sg=int(sys.argv[3]);N=int(sys.argv[4]);R=c+4*w;F=f'dbl_{c}_{w}_{sg}_{N}.csv'
def h(r,s,b): return s*G(r,1.,.3)+sg*b*G(r,c,w)
def setup():
    r=grid(R,N);k=np.searchsorted(r,2.3);b0=.02
    si=bis(lambda s:run(r[:k],h(r[:k],s,0.))[0],.1,1.,1e-5);v1=r[k-run(r[:k],h(r[:k],si[1],0.))[-1]];s=.9*si[1]
    while run(r,h(r,s,b0))[0]!=1:b0*=1.1
    bb=bis(lambda b:run(r,h(r,s,b))[0],b0/1.1,b0,1e-6);v2=r[N-run(r,h(r,s,bb[1]))[-1]]
    r=grid(R,N,(v1,v2),1e-3,.6);k=np.searchsorted(r,2.3);si=bis(lambda s:run(r[:k],h(r[:k],s,bb[0]))[0],.9*si[0],1.1*si[1],1e-10)
    return r,si,bb[0],v1,v2
def job(x):
    s=si[0]*(1-10**-x);f=lambda b:run(r,h(r,s,b))[0];lo,hi=b0/1.03,b0*1.03
    while f(lo)==1:lo/=1.05
    while f(hi)!=1:hi*=1.05
    lo,hi=bis(f,lo,hi,3e-9);q=run(r,h(r,s,hi));p=run(r,h(r,s,lo));return [x,repr(float(s)),repr(float(lo)),repr(float(hi)),repr(float(lo/s)),q[0],p[0],q[3],q[4],q[1]]
if __name__=='__main__':
    r,si,b0,v1,v2=setup();print('c w sg N',c,w,sg,N,'s_i',si,'b(.9 s_i)',b0,'v1 v2',v1,v2,flush=True)
    X=[round(float(x),3) for x in np.arange(.3,5.01,.1)];done={float(l[0]) for l in csv.reader(open(F))} if os.path.exists(F) else set()
    with get_context('fork').Pool(4) as p,open(F,'a',newline='') as fh:
        W=csv.writer(fh)
        for q in p.imap(job,[x for x in X if x not in done]): W.writerow(q);fh.flush()
    T=np.array([[float(y) for y in l[:5]] for l in csv.reader(open(F))]);T=T[np.argsort(T[:,0])];d=np.diff(T[:,4])
    print('x, q*=b*/s:');print('\n'.join('%.2f %.10f %+.2e'%(a,b,e) for a,b,e in zip(T[:,0],T[:,4],np.r_[0,d])))
