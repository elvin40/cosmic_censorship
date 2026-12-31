# Pick-function test: Hankel matrices of the Taylor coefficients of W (and K) in t=s^2 at arrival.
import numpy as np,glob,sys
def ex(a):
    c=np.zeros_like(a);c[0]=1
    for n in range(1,len(a)): c[n]=-sum(k*a[k]*c[n-k] for k in range(1,n+1))/n
    return c
def mn(w,m,off):
    A=np.array([[w[i+j+off] for j in range(m)] for i in range(m)]);d=np.sqrt(np.abs(np.diag(A)));return np.linalg.eigvalsh(A/np.outer(d,d))[0]
for N in (151,301):
  agg={}
  for f in sorted(glob.glob('../analytic/out/zero_*_%d.npz'%N)):
    z=np.load(f);C=z['C'];K=C[:]
    for j in np.linspace(N//5,N-1,8).astype(int):
        if (C[j]*.5**np.arange(41)).sum()<1e-4: continue
        W=-ex(C[j]);W[0]=0
        for nm,w in (('W',W),('K',C[j]),('eK',ex(-C[j]))):
            w=w/w[1]*1.;w=w/(w[2]/w[1])**(np.arange(41)-1.)
            for m,off in ((2,1),(2,2),(3,1),(3,2),(4,1)):
                agg.setdefault((nm,m,off),[]).append((mn(w,m,off),f[21:-4]+' %d'%j,w[1:6].round(3)))
  for k,x in agg.items(): x.sort(key=lambda a:a[0]);print(N,k,'neg %d/%d'%(sum(a[0]<-1e-9 for a in x),len(x)),x[0])
