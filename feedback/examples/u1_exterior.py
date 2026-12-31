"""Smooth exterior of the rotating two-field solution (D=4): ODE in s=log(r/r_C). 'naked': reaches s=smax with w->0 (rays escape) and mu<1."""
from u1 import *; from scipy.integrate import solve_ivp
def ext(H,w,p,s0=1e-6,smax=40.):
    o=p.o; b=H@o.B1.T; g=np.exp(o.J@(o.x*(b*b).sum(0))); gb=o.Am@g; ph=H-o.x*b; c=lambda v:complex(v[0,-1],v[1,-1]); f0=c(ph); th=c(b); ze=-1j*w*f0; a=g[-1]/gb[-1]-1; chk=(a-abs(ze)**2,abs(1j*w*th-a*th-ze)); k=1+a
    q=((a-1)*(a*th+ze)+k*(abs(th)**2-a)*th-a*ze-th)/(1j*w-2*a+1); y0=np.array([np.log(k)+s0*(abs(th)**2-a),ze-s0*(a*ze+th),(a-1)*s0,th+q*s0],complex)
    def f(l,y): s=np.exp(l);k=np.exp(y[0].real);a=k-1;W=np.exp(y[2].real);T=y[3];return s*np.array([abs(T)**2-a,-a*y[1]-T,a-1,(W*(a*T+y[1])-1j*w*T)/(-np.expm1(y[2].real))])
    e=lambda l,y:y[0].real-np.log(1e4); e.terminal=True; r=solve_ivp(f,[np.log(s0),np.log(smax)],y0,method='DOP853',rtol=1e-10,atol=1e-12,events=e); Y=r.y; return chk,a,abs(th),('trapped' if len(r.t_events[0]) else 'naked' if r.status==0 else 'fail'),(1-np.exp(-Y[0].real)).max(),np.expm1(Y[0,-1].real),np.exp(Y[2,-1].real)
z=np.load('sol/u1_w1.9154.npz')
for n in (56,72):
    p,s=refine(z['H'],float(z['w']),z['H'].shape[1],n); r=ext(s[0],s[1],p); print(n,'omega',s[1],'cone identities',r[0],'a,|theta0|,result,max mu ext,a on future cone,w end',r[1:])
for s0 in (1e-5,1e-7): print(s0,ext(s[0],s[1],p,s0=s0)[3:])
