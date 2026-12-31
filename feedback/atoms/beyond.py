"""Convexity at fixed labels for data that need NOT disperse: only no trapped sphere on rays <= v up to cone y. Setting T: data support starts at distance T (in pulse-region widths) from the center; T=0 data on [0,1], large T = data at past null infinity.
evo2 drops outer rays when mu>=.999 there. Usage: beyond.py T npairs nproc"""
from flds import *;import sys
from multiprocessing import get_context
@nb.njit(cache=True,error_model='numpy')
def evo2(v,h0,mu1=.999):
    N=len(v);E=N;A=np.full((7,N,N),np.nan);h=h0.copy();K=np.zeros(N);a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);T=np.zeros((4,N))
    for i in range(N):
        if i>=E: break
        cone(v,h,K,i,E,A[0,i],A[1,i],A[2,i],A[3,i],a,b)
        for j in range(i+1,E):
            if not (1-np.exp(A[3,i,j]-A[2,i,j])<mu1): A[:,i,j:]=np.nan;E=j;break
        A[4,i,i:E]=K[i:E];A[5,i,i:E]=h[i:E];A[6,i,i:E]=a[i:E]
        if i>=E-1: break
        d=v[i+1]-v[i];hp=h.copy();Kp=K.copy()
        for j in range(i+1,E): hp[j]+=d*b[j];Kp[j]+=d*a[j]
        cone(v,hp,Kp,i+1,E,T[0],T[1],T[2],T[3],c,e)
        for j in range(i+1,E): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
    return A
def quants(v,h):
    r,ph,L,Lb,K,H,k=evo2(v,h);C=np.exp(-np.diag(K))[:,None];om=np.exp(Lb-L);lam=np.exp(-K);M=k*r*r/(np.exp(L)*C);b=lam/om;Z=np.log(b[:1])-np.log(b)
    return {'K':K,'-lam':-lam,'-r':-r,'sqrt(1-lam)':np.sqrt(np.maximum(1-lam,0)),'sqrt K':np.sqrt(np.maximum(K,0)),'sqrt(v-r)':np.sqrt(np.maximum(v-r,0)),'K-log om':K-np.log(om),'K+L':K+L,'K+log gbar':K+Lb,'L+Z':L+Z,'Z':Z,'L':L,'-log om':-np.log(om),'M':M,'sqrt M':np.sqrt(M),'K_y':k,'-log(r-M)':-np.log(r-M),'1/r':1/r,'-b':-b}
def gridT(T,q=200):
    w=np.linspace(0,1,q+1);return np.r_[T*(1-np.geomspace(1,.5/q/T,int(16*np.log(T*q)))),T+w] if T else w
def test(v,h1,h2,cut=3):
    A,B,Cc=[quants(v,h) for h in (h1,h2,(h1+h2)/2)];o={};N=len(v);ok=np.triu(np.ones((N,N),bool),cut)
    ok0=ok&np.isfinite(A['K']+B['K']);miss=(ok0&~np.isfinite(Cc['K'])).sum()
    for n in A:
        D=A[n]+B[n]-2*Cc[n];D[~ok]=np.nan;s=np.nanmax(abs(D));e=1e-9*max(1,np.nanmax(abs(Cc[n][ok])))if n[:4]=='sqrt' else 1e-12;D=np.where(abs(D)<e*10,0,D);i=np.nanargmin(D);i=np.unravel_index(i,D.shape);o[n]=(max(0,-D[i])/s,max(0,-D[i])/(abs(A[n][i]-Cc[n][i])+abs(B[n][i]-Cc[n][i])+1e-30),v[i[0]],v[i[1]])
    return o,miss,np.isfinite(A['K'][ok]).mean(),np.isfinite(B['K'][ok]).mean(),np.isfinite(Cc['K'][ok]).mean()
def job(a):
    T,sd,q=a;g=np.random.default_rng(300+sd);v=gridT(T,q);w=np.clip(v-T,0,None);env=np.where(v>=T,np.sin(np.pi*np.clip(w,0,1))**2,0) if T else 1.
    v1=gridT(T,200);w1=np.clip(v1-T,0,None);env1=np.where(v1>=T,np.sin(np.pi*np.clip(w1,0,1))**2,0) if T else 1.
    f=[rnd(g),rnd(g)];x=g.choice([.5,.95,1.1,1.5,2.5],2);s=[thr(v1,f_(w1)*env1,1e-4) for f_ in f];h=[f_(w)*env*s_*x_ for f_,s_,x_ in zip(f,s,x)]
    if sd%3==1: h[1]=h[0]+.03*h[1]*s[0]/s[1]
    return sd,list(x),*test(v,*h,cut=max(3,q//70))
if __name__=='__main__':
    T,n,m=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);q=int(sys.argv[4]) if len(sys.argv)>4 else 200;W={};ms=0
    with get_context('fork').Pool(m) as p:
        for r in p.imap(job,[(T,s,q) for s in range(n)]):
            ms+=r[3]>0
            for k,z in r[2].items():
                if z[0]>W.get(k,((-1,),))[0][0]: W[k]=(z,r[0],r[1])
    print('T',T,'q',q,'pairs',n,'pairs where midpoint is trapped at labels free at both ends:',ms)
    for k,z in W.items(): print('%-13s worst: -min/max %.1e, rel. to increment %.1e at y-T %.3f v-T %.3f | seed %d x %s'%(k,z[0][0],z[0][1],z[0][2]-T,z[0][3]-T,z[1],z[2]))
