"""polish a dn.py solution with the two-sided solver two.py. args: dnfile out K-list xm"""
from dn import *; import sys; import two; from two import Two,lines
np.seterr(all='ignore')
def reference(u,nt=128,ym=.3,m=512,cap=.0):
    K=(len(u)-1)//2; s=DN(K,nt,ymatch=ym,oC=12); c,H=u[:-1],np.exp(u[-1]); w1,w2=s.lines(c,H); L=s.march(c[:,None],np.array([H]),[w2],keep=True); q=s.cone(L[-1][1][...,0],H)
    e2=lambda f,t:np.real(np.exp(2j*np.pi*np.outer(t,s.k))@np.fft.fft(f,axis=0)/nt); eo=lambda f,t:np.real(np.exp(1j*np.pi*np.outer(t,2*s.k+1))@np.fft.fft((f.T*np.exp(-1j*np.pi*s.tau)).T,axis=0)/nt)
    lx=np.log(q['XC']); tt=np.arange(2*m+1)/(2*m); tau=tt.copy()                        # t=tau-(log X_C)/H (units of H)
    for _ in range(3000): tau=tau+.3*(tt-(tau-e2(lx,tau)/H))
    err=abs(tt-(tau-e2(lx,tau)/H)).max(); assert err<1e-8,err
    XC=e2(q['XC'],tau); X=np.array([e2(l[1][0,:,0],tau) for l in L]); b=np.array([e2(l[1][4,:,0],tau) for l in L]); bC=e2(q['bC'],tau)
    x=np.vstack([0*XC,X/XC,1+0*XC]); B=np.vstack([1/bC,b/bC,1+0*bC]); h=eo(s.Od@c,tau); F=eo(q['F'],tau); return H,x,B,h[:-1],1/bC[:-1],F[:-1],tau,q
def mk(u,**k):
    H,x,B,h,N,F,_,q=reference(u,**k); x=np.maximum.accumulate(x,0)
    ln=lines(lambda i,X:np.interp(X,x[:,i],B[:,i]),H,ns=64,nk=40); return ln,H,h,N,F,q
if __name__=='__main__':
    z=np.load(sys.argv[1]); ln,H,h,N,F,q=mk(z['u']); print('line tails',abs(ln)[-3:].max(),abs(ln)[:,-3:].max(),'H',H,'a',q['am']); xm=float(sys.argv[4]); u=(np.load(sys.argv[5])['u'] if len(sys.argv)>5 else None)
    kp=int(np.load(sys.argv[5])['K']) if u is not None else None
    for K in map(int,sys.argv[3].split(',')):
        s=Two(K,ln=ln,xm=xm); v=s.guess(None,h,N,F,H) if u is None else Two(kp).resample(u,K)
        v,tr,ok=s.newton(v,it=15,maxstep=1.,save='sol/%s_K%d_it.npz'%(sys.argv[2],K)); i=s.info(v); print('K',K,ok,{k:float('%.10g'%x) for k,x in i.items()},flush=True); np.savez('sol/%s_K%d.npz'%(sys.argv[2],K),u=v,K=K,ln=ln,xm=xm); kp=K; u=v if tr[-1][0]<1e-3 else None
