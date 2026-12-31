"""Rotating wave control: complex massless field (flat target), self-similar h(t,x)=e^{i om t}H(x) (Hirschmann-Eardley), label frame, h_t=(B-x)h_x+(G-B)theta/x with |theta|^2 in the geometry.
Own Newton solver on global polynomials; exact real-linear linearization; frozen/back-reaction split; co-rotating and fixed field frame. usage rot.py NX"""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
import numpy as np; from scipy.integrate import solve_ivp
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../third']; import dss
nx=int(sys.argv[1]); o=dss.X(nx); x=o.x; xi=np.r_[0,1/x[1:]]; I=np.eye(nx); Th=I-o.Am; J=o.J
def geo(R):                                            # R=(re,im) of h, arrays (2,nx); complex step allowed
    b=R@o.B1.T; g=np.exp((x*(b*b).sum(0))@J.T); gb=o.Am@g; return b,g/gb[-1],gb/gb[-1]
def N(R): b,G,B=geo(R); return (B-x)*(R@o.D.T)+(G-B)*b
# initial guess: regular solution from the center, unnormalized radius y, up to the past cone
def march(h0,om):
    y0=1e-4
    def f(_,Y): y,h,p,g,b=Y; y=y.real; th=h-p; d=.5*b.real-y; return [d,1j*om*h-(g-b)*th/(2*y),d*th/y,d*g*abs(th)**2/y,d*(g-b)/y]
    return solve_ivp(f,(0,16),np.array([y0,h0*(1+2j*om*y0),h0*(1+1j*om*y0),1,1],complex),rtol=1e-10,atol=1e-12,dense_output=True)
h0,om=float(os.environ.get('H0',.6217)),float(os.environ.get('OM',1.9154446)); z=march(h0,om); y=z.y[0].real; X=y/y[-1]; k=np.r_[True,np.diff(X)>1e-13]; H=np.array([np.interp(x,X[k],z.y[1].real[k]),np.interp(x,X[k],z.y[1].imag[k])])
rot=lambda R:np.array([-R[1],R[0]])
def F(u): R=u[:-1].reshape(2,nx); return np.r_[(N(R)-u[-1]*rot(R)).ravel(),u[nx]]     # phase: Im h(0)=0
def jac(F,u,e=1e-30): return np.array([F(u+1j*e*v).imag/e for v in np.eye(len(u))]).T
u=np.r_[H.ravel(),om]
for it in range(40):
    r=F(u); d_=-np.linalg.lstsq(jac(F,u),r,rcond=None)[0]; u=u+d_*min(1,.3/abs(d_).max())
    if abs(d_).max()<1e-11: break
R=u[:-1].reshape(2,nx); om=u[-1]; b,G,B=geo(R); a=G[-1]-1; print('nx',nx,'it',it,'residual %.1e omega %.7f |h(0)| %.5f a_C %.5f shift rate 1-a_C %.5f | 2m/r on C = %.5f, constant in time'%(abs(F(u)).max(),om,abs(R[:,0]).max(),a,1-a,a/(1+a)))
L=jac(lambda v:N(v.reshape(2,nx)).ravel(),R.ravel()); l0=(B-x)[:,None]*o.D+((G-B)*xi)[:,None]*Th; L0=np.kron(np.eye(2),l0); Ro=np.kron(np.array([[0,-1],[1,0]]),I); Bk=L-L0
E=lambda A:(lambda w:w[np.argsort(-w.real)])(np.linalg.eigvals(A)); sh=lambda w,n=9:np.round(w[abs(w.imag)<6][:n],4)
print(' check L0 h=N(h): %.0e'%abs(L0@R.ravel()-N(R).ravel()).max()); print(' frozen, fixed field frame:',sh(E(L0))); print(' frozen, co-rotating frame:',sh(E(L0-om*Ro)))
for e in (0,.05,.25,.5,.75,1.): print(' co-rotating frame, eps %.2f:'%e,sh(E(L0+e*Bk-om*Ro)))
Lc=(L-Ro@L@Ro)/2; print(' full operator averaged in the FIXED field frame (term e^{2i om t} conj(psi) removed):',sh(E(Lc)))
