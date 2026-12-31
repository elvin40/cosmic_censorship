"""growing modes from the NONLINEAR evolution: map h(x) at T0 -> -h(x) after r_C shrinks by exp(-H), x=r/r_C, C = fixed ray label. Central differences, prescribed steps, block power iteration with Ritz values. No linearized operator.
args N deg K iters [threshold]"""
import os,sys; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__))+'/w'); sys.path.insert(0,'.')
from stage import *
N,deg,K,itn=map(int,sys.argv[1:5]); mode=sys.argv[5] if len(sys.argv)>5 else 's3'; XM=1.06
if mode=='thr':                                          # control: known solution
    sys.path.insert(0,'../ex'); import dss; z=np.load('../ex/sol/threshold.npz'); p=dss.Prob(64,96); H=1/z['u'][p.n]/2; f=z['u'][:p.n].reshape(64,96)
    r=np.arange(1,N+1)/N; h0=p.o.ev(r)@f[int(sys.argv[6]) if len(sys.argv)>6 else 0]; o=run(r,h0,NS,.9,True)
else:
    H=3.838; v=.9715; ff='s3e.jsonl' if N==1500 else 's3f.jsonl'; F3=Fam2('s3.npz',N); d=min((q for q in map(json.loads,open(ff)) if q['N']==N),key=lambda d:abs(d['gap'])); F3.sched(d['lo']['b'],d['c'],4.5); q=F3.tune(d['hi']['b'],d['c'],d['hi']['a'],1e-9); m=F3.r<=v
    r=F3.r[m]/v; h0=F3.h(q['a'],q['b'],q['c'])[m]; o=run(r,h0,NS,.9,True,1.,np.minimum(q['o'][3][:,6],1.)[:-3])
    # the last ray is the grid ray nearest to C
    r=r/r[-1]
N=len(r); kC=float(N); HH=o[3]; print('rays',N)
def rc(S):
    m=np.isfinite(S[0]);n=m.sum();return S[0][m][-1],n
# find step where r_C = exp(-H)
lo,hi=0,len(HH)-1
while hi-lo>1:
    m=(lo+hi)//2; S=run(r,h0,np.array([HH[m,0]-1e-15]),.9,False)[4][0]; ok=np.isfinite(S[0]).sum()>12
    if ok and rc(S)[0]>np.exp(-H): lo=m
    else: hi=m
th=HH[:hi+8,6]; us=HH[:,0]; ks=range(hi-3,hi+3); sn=np.array([(us[k]+us[k-1])/2 for k in ks]); xg=np.linspace(0,1,201)[1:]
def Phi(h):
    O=run(r,h,sn,.9,False,1.,th)[4]; L=[];Y=[]
    for S in O:
        a,n=rc(S); m=np.isfinite(S[0]); x=S[0][m]/a; y=S[1][m]; L.append(-np.log(a)); q=np.polyfit(x[3:13],y[3:13],2); Y.append(CubicSpline(np.r_[0,x[5:]],np.r_[q[2],y[5:]])(xg))
    L=np.array(L);w=[np.prod([(H-L[b])/(L[a]-L[b]) for b in range(len(L)) if b!=a]) for a in range(len(L))]; return -sum(a*y for a,y in zip(w,Y))
P0_=Phi(h0); D=P0_-CubicSpline(np.r_[0,r[2:]],np.r_[h0[2]-(h0[3]-h0[2])*r[2]/(r[3]-r[2]),h0[2:]])(xg); print('base: repetition rms (constant removed) %.4f const %.3f'%(D.std(),D.mean()),'steps',hi)
Vg=np.cos(np.outer(np.arccos(2*xg/1.-1),np.arange(deg+1)))        # polynomials on [0,1], extended to XM by their own values
Vr=np.polynomial.chebyshev.chebvander(2*r-1,deg)
rng=np.random.default_rng(1); Q=np.linalg.qr(rng.normal(size=(deg+1,K))/(1+np.arange(deg+1))[:,None])[0]
from multiprocessing.pool import ThreadPool
def dphi(q):
    f=Vr@q; e=1e-8/abs(f[r<=1]).max(); return np.linalg.lstsq(Vg,(Phi(h0+e*f)-Phi(h0-e*f))/(2*e),rcond=None)[0]
for it in range(itn):
    Z=np.array([dphi(q) for q in Q.T]).T; w=np.linalg.eigvals(Q.T@Z); w=w[np.argsort(-abs(w))]; print(it,np.round(w,3),'rates',np.round(np.log(abs(w))/H,3),flush=True); Q=np.linalg.qr(Z)[0]
