"""Resolution check of beyond.py: end states restricted to labels with sup of mu over the past < mumax; prints local relative violations. beyond2.py T mumax seeds... """
from beyond import *
def past(X): return np.maximum.accumulate(np.maximum.accumulate(np.nan_to_num(X,nan=-1),0),1)
def go(T,sd,q,mm,names=('-lam','-r','sqrt(1-lam)','K','K+L','sqrt K')):
    g=np.random.default_rng(300+sd);v=gridT(T,q);w=np.clip(v-T,0,None);v1=gridT(T,200);w1=np.clip(v1-T,0,None);e=lambda w,v:np.where(v>=T,np.sin(np.pi*np.clip(w,0,1))**2,0) if T else 1.
    f=[rnd(g),rnd(g)];x=g.choice([.5,.95,1.1,1.5,2.5],2);s=[thr(v1,f_(w1)*e(w1,v1),1e-6) for f_ in f];h=[f_(w)*e(w,v)*s_*x_ for f_,s_,x_ in zip(f,s,x)]
    if sd%3==1: h[1]=h[0]+.03*h[1]*s[0]/s[1]
    A,B,C=[quants(v,z) for z in (h[0],h[1],(h[0]+h[1])/2)];N=len(v);c=max(3,q//40);ok=np.triu(np.ones((N,N),bool),c)
    for a in (A,B): ok&=(np.isfinite(a['K']))&(1-np.exp(-past(a['-log om']))<mm)&np.isfinite(a['K'])
    mid=ok&~np.isfinite(C['K']);o=[]
    for n in names:
        D=A[n]+B[n]-2*C[n];W=abs(A[n]-C[n])+abs(B[n]-C[n]);z=np.where(ok&np.isfinite(D)&(W>1e-5*np.nanmax(np.where(ok,abs(C[n]),0))),D/(W+1e-300),9);i=np.unravel_index(np.argmin(z),z.shape);o.append('%s %.1e @%.2f,%.2f [%.3g %.3g m %.3g]'%(n,z[i],v[i[0]]-T,v[i[1]]-T,A[n][i],B[n][i],C[n][i]))
    return 'T%g sd%d x%s q%d mid lost %d/%d (mid sup mu there) | '%(T,sd,list(map(float,x)),q,mid.sum(),ok.sum())+' | '.join(o)
if __name__=='__main__':
    T,mm=float(sys.argv[1]),float(sys.argv[2])
    for sd in map(int,sys.argv[3:]):
        for q in (200,400,800): print(go(T,sd,q,mm),flush=True)
