"""saved boundary value solution (feedback/second/sol/second_K48.npz, author: other agent, read only) against the evolution: (1) field difference with free phase, sign, field shift, per half period; (2) phi_c in center time T of the exact solution; (3) evolve the exact profile with ev4 for half a period, N rays"""
import os,sys; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__))+'/w'); sys.path.insert(0,'.')
from stage import *; z=np.load('../sec48.npz'); x,h,H=z['x'],z['h'],float(z['H']); n=len(h); print('BVP H %.7f'%H,'nt',n)
F=np.r_[h,-h]; c=np.fft.fft(F,axis=0)/(2*n); k=np.fft.fftfreq(2*n,1/(2*n)); at=lambda t:np.real(np.exp(1j*np.pi*np.outer(np.atleast_1d(t)/H,k))@c)
B1=z['B'][:,-1]; G1=1/z['B'][:,0]      # gb/gb1 at center=1/gb1
a=z['G'][:,-1]/z['B'][:,-1]-1; print('mean a %.6f min %.4f max %.4f'%(a.mean(),a.min(),a.max()))
gb1=np.r_[G1,G1]; c1=np.fft.fft(1/gb1)/(2*n); inv=lambda t:np.real(np.exp(1j*np.pi*np.outer(t/H,k))@c1)
# u*-u = int_t^inf 2 e^-t/gb1 ; periodic factor e^t(u*-u)=q(t): Fourier  q'=q-2/gb1
kk=1j*np.pi*k/H; qf=2*c1/(1-kk); q=lambda t:np.real(np.exp(1j*np.pi*np.outer(t/H,k))@qf); tt=np.linspace(0,2*H,4001); Tt=tt-np.log(q(tt)); ph=at(tt)[:,0]; e=np.flatnonzero((np.diff(ph[:-1])*np.diff(ph[1:]))<0); print('BVP extrema of phi_c: T',np.round(Tt[e+1],4),'values',np.round(ph[e+1],4),'(center drift max |dphi/dT| %.3f)'%abs(np.gradient(ph,Tt)).max())
for N in (1500,3000):
    f=np.load('../field_%d.npz'%N); xs=f['x'];I=xs<=1.0001; S=CubicSpline(x,F,axis=1)(xs[I]); cs=np.fft.fft(S,axis=0)/(2*n)
    for s,Ts in (('2',(7,8,9,9.5,10,11,12)),('3',(10.6,11.5,12.5,13.5,14,14.5,15,15.5))):
        o=[]
        for T0 in Ts:
            i=np.argmin(abs(f['T'+s]-T0)); y=f['Y'+s][i][I]
            fn=lambda t:(lambda d:(d.std(),d.mean()))(y-np.real(np.exp(1j*np.pi*t/H*k)@cs)); g=np.linspace(0,2*H,400,endpoint=False); t0=g[np.argmin([fn(t)[0] for t in g])]; from scipy.optimize import minimize_scalar as ms; r=ms(lambda t:fn(t)[0],bounds=(t0-.03,t0+.03),method='bounded',options=dict(xatol=1e-7)); o.append((T0,round(r.fun,4),round(fn(r.x)[1],3),round((r.x-f['t'+s][i])%(2*H),4)))
        print('N',N,'stage',s,'(T, rms difference, shift, phase t_BVP-t_run):',o)
import warnings; warnings.filterwarnings('ignore')
for t0 in (0.,1.2):
  for N in (750,1500,3000,6000,12000):
    r=np.arange(1,N+1)/N; y=CubicSpline(x,at(t0)[0])(r); HH=run(r,y,NS,.95,True)[3]; o=[]
    for d in (.6,1.2,1.8,2.4):
        lo,hi=0,len(HH)-1
        while hi-lo>1:
            m=(lo+hi)//2; S=run(r,y,np.array([HH[m,0]-1e-15]),.95,False)[4][0]; v=S[0][np.isfinite(S[0])]
            if len(v)>12 and v[-1]>np.exp(-d): lo=m
            else: hi=m
        S=run(r,y,np.array([HH[lo,0]-1e-15]),.95,False)[4][0]; m=np.isfinite(S[0]); R=S[0][m]; d_=-np.log(R[-1]); xx=R/R[-1]; D=S[1][m]-CubicSpline(x,at(t0+d_)[0])(xx); o.append((d,'%.1e'%np.sqrt(np.trapezoid(D**2,xx)),'du %.1e'%(HH[lo,0]-(q(np.array([t0]))-np.exp(-d_)*q(np.array([t0+d_])))[0])))
    print('evolve BVP profile t0',t0,'N',N,o,flush=True)
