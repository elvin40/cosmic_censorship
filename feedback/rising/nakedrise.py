"""Rising alternating interiors phi_c'=k*g(tau), g = smoothed square wave: rate of K_c, exponent e, exterior (analytic part at C). How smooth can a rising naked interior be?"""
from ext import *
s=G(12,96,True)
def field(k,P,sm):
    H=P/2; t=np.arange(4096)/2048-.5; g=np.where(t<.5,1,-1)*np.tanh(np.minimum(np.abs((t+.5)%1),1-np.abs((t+.5)%1))*H/sm)   # period 2 in units of H
    c=np.array([2*np.mean(g*np.exp(-1j*np.pi*m*(t+.5)))for m in range(1,24,2)]); f=c/(1j*np.pi*np.arange(1,24,2)/H)*k; f=f*np.exp(-1j*np.angle(f[0])*np.arange(1,24,2)); return np.r_[f.real,-f.imag,0,np.log(H)]
if __name__=='__main__':
    for sm in (.5,.8):
        for k in (1.2,1.4,1.6):
            for P in (5.,6.5,8.,9.5):
                u=field(k,P,sm)
                try: q=s.info(u)
                except Exception: print(sm,k,P,'no interior',flush=True); continue
                w='-'
                if q['rmin']>-.02: w,E=ext(s,u,.004,rtol=1e-7,n1=12); w=w+' eta %.1e'%(E[-1][0] if E else 0)
                print('width %.1f k %.2f P %.1f <a> %.3f e %.2f min rate %.3f c %.2f amax %.3f'%(sm,k,P,q['am'],q['am']/(1-q['am']),q['rmin'],q['c'],q['amax']),w,flush=True)
