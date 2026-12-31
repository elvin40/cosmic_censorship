import sys; sys.path.insert(0,'.'); from load import *; from u1 import *
p,u=load(4.); w,l=floquet(p,u); print('D4 mult',w[:6],l[:6])
p,u=load(5.); w,l=floquet(p,u); print('D5',info(p,u),w[:6],l[:6]); q=Prob(48,72,N=3.); v,r,ok=q.newton(resample(p,u,q),tol=1e-11); w,l=floquet(q,v); print('D5 finer',ok,r,info(q,v),w[:4],l[:4])
z=np.load(H+'u1_w1.9154.npz')
for n in (z['H'].shape[1],56,40):
    q0=U1(z['H'].shape[1]); q,s=refine(z['H'],float(z['w']),z['H'].shape[1],n); e,a=q.modes(*s[:2]); print('u1',n,'P',2*np.pi/s[1],'a',a,'mu',s[2],np.round(e[:9],4))
