"""Nonlinear one-echo map: initial state s*h(t0), evolved over one basic time H at fixed label V. E=mu_C e^{-t}/2 (Hawking mass on the past cone of the unperturbed singular point).
Output per s: dlogE_in/dlog s, retained fraction R=E(H)/E(0), its ratio to e^{-H}, or the time t_* at which mu_C>0.999. usage NAME RES phase"""
import sys; from modes import *; from scipy.integrate import solve_ivp
nm,res,phase=sys.argv[1],sys.argv[2],float(sys.argv[3]); s,H,sg,c0,hf=background(nm,res); h=hf(phase*H); h=h-h[0]
mu=lambda y:1-1/(s.fields(y[None])[1][0]@s.eC)
def run(a,T=H):
    ev=lambda t,y:mu(y)-.999; ev.terminal=True
    z=solve_ivp(lambda t,y:s.rhs(y[None])[0],(0,T),a*h,method='Radau',jac=lambda t,y:s.rhs(y[None],True)[1][0],rtol=1e-8,atol=1e-10,events=ev); return z.t[-1],mu(z.y[:,-1]),z.status
print(nm,res,'phase %.3f H %.4f e^-H %.5f'%(phase,H,np.exp(-H)))
prev=None
for a in (.05,.1,.2,.3,.4,.5,.6,.7,.8,.85,.9,.93,.96,.98,.99,.995,.998,1.,1.0005,1.002,1.01,1.05,1.2):
    m0=mu(a*h)
    try: t,m,st=run(a)
    except Exception as e: print(a,'failed',e); continue
    if st==1: print('s %.4f mu_in %.5f  mu_C>0.999 at t=%.4f (retained fraction there %.4f)'%(a,m0,t,m*np.exp(-t)/m0),flush=True); prev=None; continue
    R=m*np.exp(-t)/m0; sl='' if prev is None else 'dlogR/dlogE_in %.3f'%(np.log(R/prev[1])/np.log(m0/prev[0])); print('s %.4f mu_in %.5f R %.5e R/e^-H %.4f %s'%(a,m0,R,R*np.exp(H),sl),flush=True); prev=(m0,R)
