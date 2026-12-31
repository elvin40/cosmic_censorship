"""Independent check (mf code, high-frequency and smooth waves) that the variation of K at FIXED AREA RADIUS on a ray, I = dK - K_y S/nu, S=-dr=int lam dK dv, is negative at an interior label although dK at the fixed label is positive. Base: adv2_fixed_radius.jsonl line 0."""
from adv2 import *
o=[json.loads(l) for l in open('adv2_fixed_radius.jsonl')][0];p=np.array(o['p']);P=object.__new__(Q2);P.F=1
for N in (481,961,1921):
    P.x,v=grid('center',N,1e-2);h=P.H(p);h=h/np.abs(h).max();x=1-10**(-2/(1+np.exp(-p[-1])));t=thr(v,h,30);H=(x*t*h)[0];i=6*(N-1)//16;lj=np.arange(i,N);li=np.full(N-i,i);ho,Ko=evolve(v,H,i);z=[np.zeros(N),np.zeros((1,N)),np.zeros((1,N)),np.zeros(N),np.zeros(N)];geo(v,ho[None],Ko,i,N,*z);r,g,kd=z[0],z[3],z[4];J=np.r_[0,np.cumsum(np.diff(r[i:])*(g[i+1:]+g[i:-1])/2)];nu=np.exp(-Ko[i])*np.r_[1,J[1:]/r[i+1:]]
    for c,om in ((.05,0),(.05,800),(.1,0),(.1,400)):
        f=np.exp(-((v-c)/(.1*c))**2)*np.cos(om*(v-c));n=np.trapezoid(f*f,v);_,K,k=resp(v,H[None],f[None],li,lj);k=k[0]/n;S=np.r_[0,np.cumsum(np.diff(v[i:])*(np.exp(-K[1:])*k[1:]+np.exp(-K[:-1])*k[:-1])/2)];I=k-kd[i:]*S/nu;j=[len(k)//4,len(k)//2,-1];print(N,'y=%.4f'%v[i],'c',c,'om',om,'v',np.round(v[i:][j],3),'dK(label)',np.round(k[j],3),'I(fixed radius)',np.round(I[j],3),flush=True)
