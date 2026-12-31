"""Round model. (1) smooth echoing solutions 2..5 (ladder/*.npz): a_C, mean blueshift rate, oscillation of b, the second-order coefficient, first-derivative energies.
(2) self-similar interiors: is Psi=-K.K/r^2 monotone (no trapped null geodesics) and value of the conserved-frequency rate."""
import sys,numpy as np; sys.path.insert(0,'../ladder')
from full import S
from scipy.integrate import solve_ivp
print('n | P | <a_C> | max a, min a | osc b | n*=k/(1-k) | mean int_0^1 mu^2/x^2 dx | mean int th^4/x^2 | max |h_x| on [.9,1]')
for n,f in ((2,'s2r'),(3,'s3'),(4,'s4r'),(5,'s5e')):
    d=np.load(f'../ladder/{f}.npz'); s=S(d['h'].shape[0],int(d['ne']),int(d['k']),float(d['eps']),int(d['p']),d['W'],float(d['X1'])); h=d['h']; H=float(d['H'])
    th,G,B=s.fields(h); a=G@s.eC/(B@s.eC)-1; w=s.W/s.nt; k=(a*w).sum(); b=np.r_[0,np.cumsum((1-a)*w*H)]; osc=(b-np.linspace(0,1,len(b))*b[-1]); mu=1-B/G
    q=lambda F:((F@s.AC)*w).sum(); xi2=s.xi**2; hx=np.abs(h@s.D.T)[:,(s.x>.9)&(s.x<1)].max()
    # finite b: maximal drop of b below an earlier maximum
    bb=np.r_[b,b[1:]+b[-1]]; drop=(np.maximum.accumulate(bb)-bb).max()
    print(n,'%.5f'%(2*H),'%.5f'%k,'%.4f %.4f'%(a.max(),a.min()),'osc %.3f drop %.4f'%(np.ptp(osc),drop),'%.3f'%(k/(1-k)),'%.4f %.4f %.2f'%(q(mu**2*xi2),q(th**4*xi2),hx),flush=True)
def css(K,X1=.999999):
    k=K**.5
    def f(X,y):
        h,J,E,Q=y; p=J/X; t=h-p; g=np.exp(E); B=Q/X; return [(k-(g-B)*t/X)/(B-X),h,t*t/X,g]
    ev=lambda X,y:y[3]/X-X-1e-7; ev.terminal=True
    X0=1e-3; return solve_ivp(f,[X0,5],[k*X0,k*X0**2/2,K*X0*X0/8,X0+K*X0**3/24],rtol=1e-11,atol=1e-14,method='DOP853',events=ev,dense_output=True)
print('K | max over (0,X_C) of d log Psi/d log X (must be <0: no trapped null geodesic)')
for K in (.1,1/3,.576,.697,.8,.9,.95,.98,.99,.995):
    r=css(K); X=np.exp(np.linspace(np.log(2e-3),np.log(r.t[-1]*(1-1e-6)),20001)); h,J,E,Q=r.sol(X); t=h-J/X; g=np.exp(E); B=Q/X
    d=t*t+((g-B)-X)/(B-X)-2; i=d.argmax(); print('%.4f %.4f at X/X_C %.3f, mu_C %.4f'%(K,d.max(),X[i]/r.t[-1],1-(B/g)[-1]))
