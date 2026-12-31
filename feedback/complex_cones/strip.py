"""Task 2a. Decay of the Fourier coefficients in time at several x, and nearest singularities by rational approximation (AAA) of real-time data. usage: strip.py names"""
from bg import *
from scipy.interpolate import AAA
import warnings; warnings.filterwarnings('ignore')
def width(b,v):
    """v: samples over one half period; fit log|c_k| on the range 1e-3..1e-10 of the maximum; returns delta with |c_k|~exp(-pi k delta/H)"""
    n=len(v); c=abs(np.fft.fft(np.r_[v,b.sg*v]))/(2*n); k=np.arange(1,n,2) if b.sg<0 else np.arange(2,n,2); c=c[k]; env=np.maximum.accumulate(c[::-1])[::-1]; m=(env<1e-3*env.max())&(env>1e-9*env.max()); 
    if m.sum()<5: return np.nan,k[-1]
    p=np.polyfit(k[m],np.log(env[m]),1); return -p[0]*b.H/np.pi,k[m][-1]
def poles(b,v,tmax=2.):
    """AAA of the half-period data in the variable w=exp(i pi sigma) (whole circle); poles nearest to the circle with residue above noise"""
    n=len(v); q=np.arange(2*n)/n; w=np.exp(1j*np.pi*q); f=np.r_[v,b.sg*v]; st=max(1,n//256); r=AAA(w[::st],f[::st],rtol=1e-9,max_terms=80); p=r.poles(); z=r.residues(); s=np.log(p)/(1j*np.pi); t=s*b.H; m=(abs(z/p)>1e-5*abs(f).max())&(t.imag>1e-3)&(t.imag<tmax*3); o=np.argsort(t[m].imag); return t[m][o],(z/p)[m][o]
if __name__=='__main__':
    for nm in sys.argv[1:]:
        b=Bg(nm); H=b.H; o=b.o; tt,rc=b.rhoc(b.nt); h=b.X; th,G,B=o.fields(h); print('== %s H %.4f nx %d sg %+d min rho_c %.5f (rho_c in the convention |u|/r_C)'%(nm,H,b.nx,b.sg,rc.min()))
        E=lambda X:np.real(b.ev(X)); rows=[]
        for x in [0,.25*rc.min(),rc.min(),4*rc.min(),.1,.3,.6,1.]:
            if x>1: continue
            f=h@E([x])[0]; h0=h[:,0]; v=(f-h0) if x>0 else h@o.D[0]*rc            # theta-like: difference to the center; at the center rho_c*h_x
            if x==0: vv=np.interp(np.arange(b.nt)/b.nt,np.arange(b.nt)/b.nt,v)
            w,k=width(b,v); p,z=poles(b,v); print('  x=%.5f (%.2f min rho_c): strip half-width from Fourier decay %.3f (fit up to k=%d) | nearest singularities t0+i*delta (t0 mod H): '%(x,x/rc.min(),w,k),' '.join('%.3f+%.3fi'%(q.real%H,q.imag) for q in p[:4]),flush=True)
        # zeros of theta on the real path at x=1 and near the center, for comparison
        zz=lambda v:tt[np.where(v*np.roll(v,-1)*np.r_[np.ones(len(v)-1),b.sg]<0)[0]]
        print('  real zeros of theta_C at t =',np.round(zz(th[:,-1]),3),' of h_x(t,0) at t =',np.round(zz(h@o.D[0]),3),' time of min rho_c %.3f'%tt[rc.argmin()],flush=True)
