"""seeds for the next solution: extrapolate log amplitude and phase of the center field in n, then polish with third/dn.py. seed5.py variant"""
import sys; from center import *; from start import DN; import time
np.seterr(all='ignore')
fs=('s2r','s3','s4a'); C=[];P=[];HH=[]
for f in fs: c,H=cen(f); c=align(c); m=16; C.append(np.log(abs(c[:m]))); P.append(np.unwrap(np.angle(c[:m]))); HH.append(H)
v=int(sys.argv[1]); th=[1.,.5,0.,.75,.25,1.25][v]   # weight of the quadratic correction (1: quadratic, 0: linear)
ex=lambda a:a[2]+(a[2]-a[1])+th*(a[2]-2*a[1]+a[0]); lc,ph=ex(C),ex(P); H=ex(HH) if v%2 else HH[2]+1.845; j=np.arange(16); K=24
la=np.r_[lc,lc[-1]+(lc[-1]-lc[-2])*np.arange(1,K-15)]; pa=np.r_[ph,ph[-1]+(ph[-1]-ph[-2])*np.arange(1,K-15)]; c=np.exp(la+1j*pa); u=np.r_[c.real,-c.imag,np.log(H)]; print('seed',v,'P',2*H,'amp',abs(c[:4]),flush=True)
for K,nt,ym,oC,cfl in ((20,160,.45,20,1.),(28,224,.45,24,.8)):
    k0=(len(u)-1)//2; m=min(k0,K); w=np.zeros(2*K+1); w[:m]=u[:m]; w[K:K+m]=u[k0:k0+m]; w[-1]=u[-1]; w0=w
    if K>20: w[m:K]=C24[0][m:K]; w[K+m:2*K]=C24[1][m:K]
    else: C24=(u[:k0].copy(),u[k0:2*k0].copy())
    s=DN(K,nt,ymatch=ym,oC=oC,cfl=cfl); t=time.time()
    try: u,tr,st=s.newton(w[:-1],np.exp(w[-1]),it=14 if K<24 else 10)
    except FloatingPointError as e: print('no cone'); break
    print(v,K,st,'%.0fs'%(time.time()-t),[('%.1e'%x[0],round(x[1],4),round(x[1]*(1-x[2]),5)) for x in tr][::3]+[tr[-1][:3]],flush=True); np.savez('seed5_%d_K%d'%(v,K),u=u)
