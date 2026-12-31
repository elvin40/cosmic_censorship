"""(F) with high-frequency added fields on stored bases of adv2.jsonl: q=D_h(f)/(e^K K2(f)) at arrival V=1 and labels y=11/16,6/16, fine grids."""
from adv2 import *
import sys
for l in open('adv2.jsonl'):
    o=json.loads(l);p=np.array(o['p']);kind=o['key'][0];S={'unif':1,'center':1e-2,'ray':3e-2}[kind];P=object.__new__(Q2);P.F=1;print(o['key'],'rho(17)',round(o['best'],3))
    for N in (481,961):
        P.x,v=grid(kind,N,S);h=P.H(p);h=h/np.abs(h).max();x=1-10**(-2/(1+np.exp(-p[-1])));t=thr(v,h,30);G=(N-1)//16;li=np.array([16,11,6])*G;lj=np.array([16,16,16])*G;H=x*t*h;out=[]
        cs=np.linspace(.04,.98,24);w=.02;F=np.array([np.exp(-((P.x-c)/w)**2)*np.cos(om*(P.x-c)) for om in (0,90) for c in cs]);q=[]
        for f in F:
            _,K,k=resp(v,H,f[None],li,lj);k0=resp(v,0*H,f[None],li,lj)[2];q.append(k[0]/k0[0]*np.exp(-K))
        q=np.array(q).reshape(2,24,3);q=np.where(np.isfinite(q),q,9e9);print(' ',N,'x %.4f'%x,'K',np.round(K,4),'min q per label: om0',np.round(q[0].min(0),4),'at c',np.round(np.interp(cs[q[0].argmin(0)],P.x,v),3),'| hf',np.round(q[1].min(0),4),'at',np.round(np.interp(cs[q[1].argmin(0)],P.x,v),3),flush=True)
