"""Test of (E): W(v;s)/s^2 nondecreasing in s, W=1-exp(-K)=1-U'(v)/2; also K/s^2, (2v-U)/s^2, log sup gb/s^2. Lines L1-L14, R0-R9 of order.py and random lines (seeds 100..). All s pairs neighboring, dispersing and collapsing (rays that arrive).
Also Z = s*^2 max_v K2(v) (K2 from the smallest s): (E) implies Z<=1. mono2.csv: line,N,min rel. step of W/s^2,K/s^2,T/s^2,L/s^2, Z, min of (1-(s/s*)^2)/exp(-K)... (<=1 if (E))"""
import csv
from multiprocessing import get_context
import order as O
from red import *
X=np.r_[.02,np.arange(.1,.95,.1),.95,.98,.99,.997,.999,.9999,1.02,1.1,1.3,1.7]
def one(z):
    l,N=z;R,f,s0=O.D[l] if l in O.D else O.rnd(int(l[1:]));r=grid(R,N);h=f(r);p=None;m=[9.]*4;Z=0;C=0
    for x in X:
        a=q(r,s0*x*h);n=a[1]-4;j=np.arange(N//25,max(n,N//25+1));Y=[-np.expm1(-a[6]),a[6],2*r-a[5],np.log(a[9])];Y=[y/x**2 for y in Y]
        if p is None: Z=np.nanmax(Y[1][j])
        else:
            for i in range(4):
                u,v=p[i][j],Y[i][j];ok=np.isfinite(u)&np.isfinite(v)&(u*x**2>1e-4)&(np.arange(N)[j]<p[4]-4)
                if ok.any(): m[i]=min(m[i],float((v[ok]/u[ok]-1).min()))
        if x<1: C=max(C,float(np.nanmax(1-np.exp(-a[6][j]))/x**2))
        p=Y+[a[1]]
    return [l,N]+['%.3g'%t for t in m]+['%.4f'%Z,'%.4f'%C]
if __name__=='__main__':
    F='mono2.csv';done={(w[0],int(w[1])) for w in csv.reader(open(F))} if os.path.exists(F) else set()
    J=[(l,N) for N in (1000,2000) for l in list(O.D)+['R%d'%i for i in range(100,100+int(sys.argv[1]))] if (l,N) not in done]
    with open(F,'a',newline='') as fh,get_context('fork').Pool(12) as p:
        for o in p.imap_unordered(one,J): csv.writer(fh).writerow(o);fh.flush()
    W=list(csv.reader(open(F)))
    for N in ('1000','2000'):
        A=np.array([[float(t) for t in w[2:]] for w in W if w[1]==N]);print('N',N,'lines',len(A),'min step W,K,T,L /s^2:',A[:,:4].min(0),'| negative:',(A[:,:4]<0).sum(0),'| Z max %.4f min %.4f | max W s*^2/s^2 below s*: %.4f'%(A[:,4].max(),A[:,4].min(),A[:,5].max()))
    print([w for w in W if w[0][0]=='L' and w[1]=='2000'])
