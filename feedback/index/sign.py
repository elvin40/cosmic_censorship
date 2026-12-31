"""Harmonic state of ../rising/gen.py from a collocation solution (npz), its residual, and theta at the end of the exterior march (as thsign.py). sign.py NAME file.npz K"""
import os,sys,json; D=os.path.dirname(os.path.abspath(__file__)); f=os.path.abspath(sys.argv[2]); os.chdir(D+'/../stable_naked'); sys.path.insert(0,'.'); sys.path.insert(1,'../ladder')
from ext import *; from full import S
z=np.load(f); h,P,kp=z['h'],float(z['P']),float(z['kap']); nt=len(h); s=S(nt,int(z['ne']),int(z['k']),.04,W=z['W'],X1=1.04); assert abs(s.x-z['x']).max()<1e-12
k=np.fft.fftfreq(nt,1/nt); D1=np.real(np.fft.ifft(2j*np.pi*k[:,None]*np.fft.fft(np.eye(nt),axis=0),axis=0))/s.W[:,None]/P
G0=s.fields(h)[1][:,0]; Y=np.linalg.solve(D1-np.eye(nt),-G0); T=s.t(P); U=T-np.log(Y); y=h[:,0]-kp*np.log(1/Y)*1   # phi_c=h0+kp*t = periodic(U)+kp*U, U=t-log Y
y=h[:,0]+kp*np.log(Y); K=int(sys.argv[3]); w=2*np.pi*np.arange(1,K+1)/P; A=np.c_[np.ones(nt),np.cos(np.outer(U,w)),np.sin(np.outer(U,w))]; c,_,_,_=np.linalg.lstsq(A,y,rcond=1e-10); print(sys.argv[1],'fit error %.1e'%abs(A@c-y).max(),'smallest dU/dt %.2f'%(1-D1@np.log(Y)).min())
u=np.r_[c[1:],kp,np.log(P)]; g=G(K,4*K,False); q=g.info(u); print('  gen.py: c %.2e P %.5f <a> %.5f (collocation P,k: %.5f %.5f)'%(q['c'],q['P'],q['am'],P,kp),flush=True)
u,tr,st=g.newton(u,it=15); q=g.info(u); q.pop('rt'); print('  after Newton:',st,'c %.2e P %.5f <a> %.5f k %.5f'%(q['c'],q['P'],q['am'],q['kap']),flush=True); json.dump([dict(u=u.tolist(),q=dict(kap=float(u[-2])))],open('../index/sol/%s.json'%sys.argv[1],'w'))
t=np.linspace(0,P,20001); d=(-np.sin(np.outer(t,w))*w@u[:K]+np.cos(np.outer(t,w))*w@u[K:2*K])+kp; print('  zeros of phi_c per period',int(np.sum(d[1:]*d[:-1]<0)),'major %.3f minor %.3f'%((d>0).mean()*P,(d<0).mean()*P))
for nt_ in (3*K,4*K):
    nt_+=nt_%2; g=G(K,nt_,False); w_,L=ext(g,u,.01,rtol=1e-8,n1=12); sg=np.sign(u[-2]); q0=g.cone(g.march(u[:,None],[g.lines(u)[1]])[0][...,0],np.exp(u[-1]),u[-2])['th0']*sg; l,y=L[-1]; th=(y[0]-y[1])*sg; print('  ',w_,'| theta*sign(k) on C %.2f to %.2f | at the end %.2f to %.2f, fraction positive %.2f'%(q0.min(),q0.max(),th.min(),th.max(),(th>0).mean()),flush=True)
