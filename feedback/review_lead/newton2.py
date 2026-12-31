"""EXAMPLES solver (dss.py unchanged) at the resolution that the ridge near x=0.1 needs; guess = field.py values by splines, no polynomial fit. args N nt nx [t0]; also finite-difference residual of the evolved field"""
from newton import *
from scipy.integrate import cumulative_simpson
def spl(N,t0,ns=256,k='3',hp=3.838):
    z=np.load('field_%d.npz'%N); x=z['x'];I=x<=1.0001;T=z['T'+k];t=z['t'+k]; S=CubicSpline(t,z['Y'+k][:,I]); a=CubicSpline(T,t)(t0); s=a+np.arange(ns)/ns*hp; H=S(s); c0=(S(a)+S(a+hp)).mean()/2; H=H-c0; b=-(S(a+hp+np.arange(20)/ns*hp)-c0); w=np.linspace(0,1,20)[:,None]; H[:20]=w*H[:20]+(1-w)*b; return x[I],H,S,a
if __name__=='__main__':
    N,nt,nx=map(int,sys.argv[1:4]); t0=float(sys.argv[4]) if len(sys.argv)>4 else 10.5; x,H,S,a=spl(N,t0)
    # finite-difference residual of h_t=(gb/gb1-x)h_x+(g-gb)b/gb1
    s=np.linspace(a+.1,a+3.7,120); h=S(s); ht=S(s,1); hx=CubicSpline(x,h,axis=1)(x,1); I=np.array([CubicSpline(x,y).antiderivative()(x) for y in h]); ph=np.where(x>0,I/np.maximum(x,1e-9),h); b=np.where(x>0,(h-ph)/np.maximum(x,1e-9),hx/2); f=x*b*b; g=np.exp(np.array([CubicSpline(x,y).antiderivative()(x) for y in f])); G=np.array([CubicSpline(x,y).antiderivative()(x) for y in g]); gb=np.where(x>0,G/np.maximum(x,1e-9),1.); g1=gb[:,-1:]; R=ht-(gb/g1-x)*hx-(g-gb)*b/g1
    print('finite-difference residual of the evolved field: rms h_t %.2f, rms residual at x=0,.05,.1,.2,.5,.8,1:'%np.sqrt(np.mean(ht**2)),np.round(np.sqrt(np.mean(R**2,0))[[0,10,20,40,100,160,200]],4))
    p=dss.Prob(nt,nx); Hn=CubicSpline(x,H,axis=1)(p.o.x); u=tim(Hn,nt,3.838); R=p.F(u).reshape(nt,nx); i=dss.info(p,u); print('start rms residual %.2e'%np.sqrt(np.mean(R**2)),i); t=time.time(); v,r,ok=p.newton(u,tol=1e-9,it=25,stall=25,verb=True); j=dss.info(p,v); print('converged',ok,r,j,'moved rms %.4f'%np.sqrt(np.mean((v[:p.n]-u[:p.n])**2)),'%.0fs'%(time.time()-t)); np.savez('nw_%d_%d_%d_%.1f.npz'%(N,nt,nx,t0),u=v,nt=nt,nx=nx,ok=ok)
    if ok: w,l=dss.floquet(p,v); print('multipliers',np.round(w[:8],3),'rates',np.round(l[:8],4))
