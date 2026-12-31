"""3.1, 3.4: candidates against the evolved field. (a) self-similar profiles for every K=k^2, (b) known solution waveform with free u*, stretch, phase, shift, sign"""
import os,sys; sys.dont_write_bytecode=True; os.environ['OMP_NUM_THREADS']='4'; W=os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
import numpy as np, json; from scipy.interpolate import CubicSpline; from scipy.optimize import least_squares
sys.path.insert(0,W+'/ex'); import dss
z=np.load('field_3000.npz'); x=z['x']; I=x<=1.0001; xi=x[I]; T=z['T3']; m=(T>10.4)&(T<15.2); Y=z['Y3'][m][:,I]; T=T[m]
o=dss.X(56)
C=np.polynomial.chebyshev; Z=C.chebfit(2*xi-1,Y.T,30).T; hc=np.array([C.chebval(2*o.x-1,c) for c in Z]); b,g,gb=dss.geo(o,hc); a=(g/gb)[:,-1]-1; mu=(1-gb/g).max(1); ph=hc-o.x*b; tt=z['t3'][m]
print('a on C min %.3f max %.3f'%(a.min(),a.max()),'max mu %.4f'%mu.max()); 
for t0 in (10.45,10.7,11.0,11.3): 
    s=np.linspace(t0,t0+3.838,400); print('mean over t of a, half period from T=%.2f: %.4f'%(t0,np.trapezoid(CubicSpline(T,a)(s)*CubicSpline(T,tt)(s,1),s)/(tt[np.argmin(abs(T-t0-3.838))]-tt[np.argmin(abs(T-t0))])),end='; ')
print(); dphi=CubicSpline(T,Y[:,0])(T,1); print('rate of phi_c per T: max |.| %.3f, fraction of time with |rate| within 10%% of 0.835: %.3f'%(abs(dphi).max(),np.mean(abs(abs(dphi)-.835)<.0835)))
from scipy.integrate import solve_ivp
def prof(K):
    """self-similar interior with rate k, from ../amplitude_cone/t5.py bode (same ODE)"""
    q=1-K;k=np.sqrt(K);kap=K/q;A=1/K;X=1e-7
    f=lambda l,y:(lambda p,w:[kap*(1-w)+p*w*(A*w*w+2*w-1),-1-p*(1+2*w+A*w*w),p,p*w/k])(np.exp(y[1]),y[0])
    s=solve_ivp(f,[-np.log(1-X),60.],[kap*X/2+K*(4-3*K)/(12*q*q)*X*X,np.log(1/X-(2-K)/(2*q)),np.log(X),0],rtol=1e-11,atol=1e-14,method='DOP853'); r=np.exp(s.y[2]-s.y[2,-1]); h=s.y[3]+s.y[0]/k; i=np.r_[True,np.diff(r)>1e-14]; r=np.r_[0,r[i]];h=np.r_[h[0],h[i]]; return np.interp(xi,r,h)
sz={int(n):float(v) for n,v in json.load(open('../counting/smooth_zeros.json')).items()}
f1=np.load('ex/sol/css_K0.5761.npz'); oo=dss.X(int(f1['nx'])); d=oo.ev(xi)@f1['f']-prof(sz.get(1,.5761)); print('check of prof against css n=1: rms %.1e or sign-flipped %.1e'%(d.std(),(oo.ev(xi)@f1['f']+prof(sz.get(1,.5761))).std()))
def mis(p): r=np.array([min((y-s*p).std() for s in (1,-1)) for y in Y]); return r.min(),np.median(r),r.max(),T[r.argmin()],a[r.argmin()]
print('rms of h over x (constant removed at each T): min %.3f median %.3f'%(Y.std(1).min(),np.median(Y.std(1))))
for n in sorted(sz)[:5]: print('n',n,'K=a=%.4f'%sz[n],'rms mismatch min %.3f median %.3f max %.3f at T %.2f a_C there %.3f'%mis(prof(sz[n])),'rms profile %.3f'%prof(sz[n]).std())
r=[(mis(prof(K))[0],K) for K in np.arange(.05,.96,.025)]; print('best over every K (rough ones included): %.3f at K=%.3f'%min(r)); r=[(mis(prof(K))[1],K) for K in np.arange(.05,.96,.025)]; print('best median over T: %.3f at K=%.3f'%min(r))
# deviation from n=2 along the orbit, relative to size of n=2
# (b) waveform
th=np.load('ex/sol/threshold.npz'); p=dss.Prob(64,96); F=th['u'][:p.n].reshape(64,96)[:,0]; P=1/th['u'][p.n]; F=np.r_[F,-F]; Fs=CubicSpline(np.arange(129)/128*P,np.r_[F,F[0]],bc_type='periodic')
for (A,B,k) in ((6.6,12.9,'2'),(10.4,16.,'3')):
    Tk=z['T'+k]; m=(Tk>A)&(Tk<B); t=Tk[m];y=z['Y'+k][m][:,0]; e=np.exp(-t); best=None
    for s in (1.,.45,.7,1.5):
      for q0 in np.arange(0,P,P/12):
        for fre in (0,1):
          def R(v): w=e+np.exp(v[0])-e.min()*0; T2=-np.log(w); return y-Fs((T2*(v[3] if fre else 1.)+v[1])%P)-v[2]
          s0=s if fre else 1.
          l=least_squares(R,[-B-1.,q0-s0*t[0],0.,s0],max_nfev=200); c=np.sqrt(np.mean(l.fun**2)); best=best or {}; 
          if fre not in best or c<best[fre][0]: best[fre]=(c,l.x)
    print('known solution against phi_c, T %.1f-%.1f: rms data %.3f; best rms with free u*, phase, shift %.3f; plus free stretch of log time %.3f (stretch %.3f)'%(A,B,y.std(),best[0][0],best[1][0],best[1][1][3]))
