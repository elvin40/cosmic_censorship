"""The interior-label case of adv2.jsonl key [center,0]: which dust ray gives I<0, and K-response of a high-frequency wave there."""
from adv2 import *
import sys
o=[json.loads(l) for l in open('adv2.jsonl')][int(sys.argv[1])];p=np.array(o['p']);kind=o['key'][0]
for N in (33,65):
    P=Q2(kind,N);h=P.H(p);h=h/np.abs(h).max();x=1-10**(-2/(1+np.exp(-p[-1])));t=thr(P.v,h,24);H=x*t*h;v=P.v;li,lj=P.li[2],P.lj[2];w,K=W(v,H[0],P.li,P.lj);L=background(v,H)[1]
    D=np.array([sum(.5*w[2][i,j]/L[i,j]**2 for i in range(min(c,li)+1) for j in (c,c+1) if j>i) for c in range(N-1)])/np.diff(v)
    print(N,'x',x,'label y=%.4f V=1 K=%.4f'%(v[li],K[2]));print(' v_c',np.round(v[:-1:N//16],4));print(' dust I-response/energy',np.round(D[::N//16],4))
for N in (801,1601):
    xg,v=grid(kind,N,1e-2);P.x=xg;h=P.H(p);h=h/np.abs(h).max();t=thr(v,h,30);G=(N-1)//16;li=np.array([6,6,6,6,6,6])*G;lj=np.array([7,8,10,12,14,16])*G
    for c in (.02,.05,.09,.12,.2,.4,.7):
        for om in (0,40/c):
            f=np.exp(-((v-c)/(.1*c))**2)*np.cos(om*(v-c));n=np.trapezoid(f*f,v);_,K,k=resp(v,x*t*h,f[None],li,lj);k0=resp(v,0*h,f[None],li,lj)[2];print(N,'c',c,'om %d'%om,'K',np.round(K,4),'K-response/energy',np.round(k[0]/n,4),'flat',np.round(k0[0]/n,4))
