"""Search over the outer packet: phi = s G(1,.3) + b exp(-((r-c)/w)^2) cos(k(r-c)+al). q*(x)=b*/s at s=s_i(1-10^-x). Columns: q* differences between successive x. A positive difference = q* increases toward s_i = H fails on lines in between.
Usage: sweep.py N -> sweep_N.csv (resumed)"""
import csv,os,sys
from multiprocessing import get_context
from ev import *
X=(1.,1.5,2.,2.5,3.,3.5,4.,4.5)
def h(r,s,b,c,w,k,al): e=np.exp(-((r-c)/w)**2);y=k*(r-c)+al;return s*G(r,1.,.3)+b*(e*np.cos(y)+r*e*(-2*(r-c)/w**2*np.cos(y)-k*np.sin(y)))
def job(a):
    N,v=a;c,w,k,al=v;R=c+4*w;T=min(2.6,c-2.5*w);r=grid(R,N,(1.95,),1e-3,.4);K=np.searchsorted(r,T);b0=.01
    f0=lambda s:run(r[:K],h(r[:K],s,0.,*v))[0];lo,hi=bis(f0,.24,.26,1e-7);v1=r[K-run(r[:K],h(r[:K],hi,0.,*v))[-1]];s=.99*hi
    while run(r,h(r,s,b0,*v))[0]!=1:b0*=1.1
    lo,b=bis(lambda b:run(r,h(r,s,b,*v))[0],b0/1.1,b0,1e-6);v2=r[N-run(r,h(r,s,b,*v))[-1]]
    r=grid(R,N,(v1,v2) if v2>v1+.05 else (v1,),1e-3,.6);K=np.searchsorted(r,T);si=bis(lambda s:run(r[:K],h(r[:K],s,b,*v))[0],hi*.98,hi*1.02,1e-10);q=[]
    for x in X:
        s=si[0]*(1-10**-x);f=lambda b:run(r,h(r,s,b,*v))[0];d=.03;l,u=b*.97,b*1.03
        while f(l)==1:l/=1.05
        while f(u)!=1:u*=1.05
        q.append(bis(f,l,u,1e-8)[0]/s)
    return [N,*v,repr(float(si[0])),float(v1),float(v2)]+[repr(float(y)) for y in q]
if __name__=='__main__':
    N=int(sys.argv[1]);F=f'sweep_{N}.csv';V=[(c,w,0.,al) for c,w in ((2.5,.1),(2.7,.15),(2.9,.2),(3.2,.1),(4.,.2)) for al in (0.,np.pi)]
    V+=[(c,w,k,al) for c,w,k in ((3.,.25,6.),(3.,.25,10.),(4.,.6,3.),(4.,.6,6.),(6.,1.,2.),(6.,1.,4.),(8.,1.5,2.)) for al in (0.,np.pi/2,np.pi,3*np.pi/2)]
    V=[tuple(round(float(x),6) for x in v) for v in V];done={tuple(float(x) for x in l[1:5]) for l in csv.reader(open(F))} if os.path.exists(F) else set()
    with get_context('fork').Pool(8) as p,open(F,'a',newline='') as fh:
        W=csv.writer(fh)
        for q in p.imap_unordered(job,[(N,v) for v in V if v not in done]):
            W.writerow(q);fh.flush();y=np.array([float(t) for t in q[8:]]);print(q[1:5],'v %.3f %.3f q %.5f '%(q[6],q[7],y[-1]),' '.join('%+.1e'%t for t in np.diff(y)),'<<<' if (np.diff(y)>0).any() else '',flush=True)
