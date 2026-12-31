import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import solve_banded

print("1. focal length: exact vacuum plane wave F''=hF, G''=-hG, h=A nu cos(nu u); dust limit pi/(sqrt2 A)")
A=1.0; L=np.pi/np.sqrt(2)/A
for nu in (10,40,160,640):
    out=[]
    for s in (1,-1):
        # start with zero averaged slope and averaged value 1
        ev=lambda u,y:y[0]
        ev.terminal=True
        r=solve_ivp(lambda u,y:[y[1],s*A*nu*np.cos(nu*u)*y[0]],[0,6],[1-s*A/nu,0],events=ev,rtol=1e-9,atol=1e-11,max_step=0.3/nu)
        out.append(r.t_events[0][0])
    print(f"  nu={nu:4d} focal lengths F,G = {out[0]:.4f} {out[1]:.4f}  dust limit {L:.4f}")

print("2. persistence of theta<0: solution of -v''+b(x,v)+K v=0 on a circle, reached from above")
def top(b,db,K,lam,eps,N):
    # Newton on implicit Euler steps from the supersolution v=eps, step small enough for monotonicity
    x=np.linspace(0,2*np.pi,N,endpoint=False); dx=x[1]-x[0]
    v=np.full(N,eps); dt=0.4*lam/A2
    off=-dt/dx**2; Mx=0
    k=2*np.pi*np.fft.rfftfreq(N,dx); lamk=(2-2*np.cos(k*dx))/dx**2
    c=1.5*A2/lam+K   # explicit shift: monotone (order-preserving) scheme
    for it in range(400000):
        rhs=(c-K)*v-b(x,v)
        w=np.fft.irfft(np.fft.rfft(rhs)/(c+lamk),N)
        Mx=max(Mx,(w-v).max())
        if abs(w-v).max()<1e-9: break
        v=w
    return x,v,Mx,it
A2=1.0; eps=0.3; K=2*3*A2/eps
for lam in (0.04,0.02,0.01,0.005):
    N=int(2*np.pi/lam*10)
    cases={"normal":lambda x,v:A2*np.cos(v/lam),
           "slow phase":lambda x,v:A2*np.cos(v/lam+3*np.sin(x)),
           "oblique":lambda x,v:A2*np.cos((v+0.5*np.sin(x))/lam),
           "two waves":lambda x,v:.5*A2*np.cos(v/lam+2*np.sin(x))+.5*A2*np.cos((1.618*v+.3*np.cos(2*x))/lam)}
    s=[]
    for name,b in cases.items():
        x,v,Mx,it=top(b,None,K,lam,eps,N)
        s.append(f"{name}: min v={v.min():+.4f} max theta-excess={(-K*v).max():+.3f} upstep={Mx:.0e}")
    print(f"  lam={lam}: "+"; ".join(s))

print("3. free gas f<=F0, |x|<=R, E<=P at t=0: V*d*l on late cones ~ v^-2: solid angle of directions at distance t")
for t in (10,40,160):
    # solid angle of directions w with |x-t w|<=R=1 at |x|=t : 2pi(1-cos th), sin(th/2)=1/(2t)
    th=2*np.arcsin(1/(2*t)); print(f"  t={t}: solid angle*t^2/pi = {2*np.pi*(1-np.cos(th))*t*t/np.pi:.6f}")
print("4. brightness: s^2 rho <= C s^(2-4 kappa): exponents", {k:2-4*k for k in (0,.25,.5,2/3)})
