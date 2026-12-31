"""One-sided claim of GAS_LIMIT Theorem 1, own test: v_t = v'' - osc(x,v) - b_z*v - K v, start above, periodic x in [0,1].
osc has size 1 and weak limit 0; expected liminf min v >= 0. Start below for comparison."""
import numpy as np
def run(lam,ph,K,start,N=2048,T=3.):
    x=np.arange(N)/N;k=(2*np.pi*np.fft.fftfreq(N,1/N))**2;v=np.full(N,start);dt=.1*lam;I=1/(1+dt*(k+K));mono=0
    for i in range(int(T/dt)):
        w=np.fft.ifft(np.fft.fft(v-dt*(np.cos(ph(x,v,lam))-2*v))*I).real;mono=max(mono,(w-v).max());v=w
    return v.min(),v.max(),mono
P={'normal':lambda x,z,l:z/l,'oblique':lambda x,z,l:(z+.3*np.sin(2*np.pi*x))/l,'curved':lambda x,z,l:(z*(1+.5*np.cos(2*np.pi*x))+.1*np.cos(4*np.pi*x))/l}
for n,p in P.items():
    for lam in (.04,.02,.01,.005):
        a=run(lam,p,10.,.3);b=run(lam,p,10.,-.3);print(n,lam,'from above: min %.4f max %.4f (max increase %.1e)'%a,'| from below: min %.4f'%b[0],flush=True)
