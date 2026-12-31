"""device 2. model at sigma=(1+i t)sigma0: 1-lam scaled linearly in sigma. defect d = dRHS - d(K_y).
A: h of the model solves h_y=K_y theta in the model geometry. B: h of the model = scaled h (frozen geometry). F: true solution, quantity D log K_y - e^K."""
import numpy as np;from fam import run,thr;from scan import dat,D
def cones(v,K,h,mode,Kp=None):
    N=len(v);dv=np.diff(v);R=np.zeros((N,N),complex)
    ct=lambda f,i:np.concatenate([[0],np.cumsum(.5*(f[1:]+f[:-1])*dv[i:])])
    def th(i,h):
        l=np.exp(-K[i,i:]);r=ct(l,i);psi=ct(h*l,i);t=h.copy();t[0]=0;t[1:]-=psi[1:]/r[1:]
        with np.errstate(all='ignore'): q=t*t*l/r
        q[0]=0;L=ct(q,i);g=np.exp(L);u=ct(t*t*g*l,i);R[i,i+1:]=np.exp(-K[i,i])*u[1:]/r[1:]**2
        return t
    t=th(0,h)
    for i in range(N-1):
        dK=K[i+1,i+1:]-K[i,i+1:]
        if mode=='B': h=Kp[i+1,i+1:]
        else:
            h1=h[1:]+t[1:]*dK
            for _ in range(3): t1=th(i+1,h1);h1=h[1:]+.5*(t[1:]+t1)*dK
            h=h1
        t=th(i+1,h)
        if mode=='S': Kp[i+1,i+1:]=h
    return R
def test(v,p,s,T=1e-20):
    N=len(v);P=np.concatenate([[0],np.cumsum(.5*(p[1:]+p[:-1])*np.diff(v))]);h0=(P+v*p)*s+0j
    _,K,last=run(v,p*s*(1+.5j*T),1.,1.,1.,True);assert last>=N-1
    KR=K.real;w=-np.expm1(-KR);KM=-np.log1p(-w*(1+1j*T));i,j=np.triu_indices(N,1);g=(i>=4)&(j-i>=4)&(KR[i,j]>1e-8);I,J=i[g],j[g]
    H=np.zeros((N,N),complex);H[0]=h0*(1+.5j*T)
    RF=cones(v,K,h0*(1+.5j*T),'S',H);RA=cones(v,KM,h0*(1+.5j*T),'A')
    HB=H.real*(1+.5j*T);RB=cones(v,KM,HB[0],'B',HB);o=[]
    ref=RF.real*np.exp(KR)
    for nm,R in(('A',RA),('B',RB),('F',RF)):
        d=R.imag/T-(ref if nm!='F' else ref);q=(d/np.maximum(ref,1e-300))[I,J];cum=np.cumsum(.5*(d[1:]+d[:-1])*np.diff(v)[:,None],0)
        c=np.where(np.arange(N)[None]>=np.arange(1,N)[:,None],cum,0);c=(c/np.maximum(w[1:]*np.exp(KR[1:]),1e-300))[I-1,J]
        o.append('%s: neg %.1f%% min d/K_y e^K %.3f, min int d dy/(e^K-1) %.4f'%(nm,100*np.mean(q<-1e-3),q.min(),c.min()))
    ex=(K.imag/T-np.expm1(KR))[I,J]/np.expm1(KR)[I,J];o.append('true excess min %.4f'%ex.min());return o
if __name__=='__main__':
    for N in(101,201):
        v=np.linspace(0,1,N)
        for k in D[1:]:
            p=dat(k,v);s=thr(v,p)
            for fr in(.05,.9,.99): print(N,k,fr,' | '.join(test(v,p,s*fr)),flush=True)
