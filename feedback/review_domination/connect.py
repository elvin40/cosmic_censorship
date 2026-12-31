"""Does an orbit that leaves solution 1 along its leading direction v converge to K=1/3 (a_C=1/3, theta_C=3^.5, zeta=-3^-.5)?
Nonlinear label-frame flow h_t=(B-y)h_y+(G-B)theta/y on [0,1] (own grid of scale.py). y=1 is an ingoing ray. Initial state: h1(b*y) with h1 = solution 1 + e*v.
b is found by bisection so that the outer ray is the past cone of the first singular point: b too small -> the ray reaches a regular center (a_C->0); b too large -> a_C blows up.
usage: connect.py e"""
import sys; e0=float(sys.argv[1]); sys.argv=['scale.py','s1_48x64','120','.3','800']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open(__file__.replace('connect.py','scale.py')).read().split('sgn=1.')[0].replace("np.savez(D0+'/%s_v.npz'%nm","(lambda *a,**k:None)('x'"))
def F(x):
    th=x-A@x; g=np.exp(I@(th*th*yi)); g=g/(A@g)[-1]; B=A@g; return (B-y)*(Dy@x)+(g-B)*th*yi, g[-1]/B[-1]-1, th[-1]
e=e0; base=h[0]-h[0,0]+e*v0/abs(v0).max(); sp=make_interp_spline(s,base,k=5); dt=.002
def run(b,n,rec=False):
    x=sp(np.arcsinh(b*y/eps)); out=[]
    for i in range(n):
        k1,a_,t_=F(x); ze=-(A@k1)[-1]
        if rec and i%500==0: out.append((i*dt,a_,t_,ze,x-x[0]))
        if not np.isfinite(a_) or a_>1.5: return 1,out
        if a_<.03: return -1,out
        k2=F(x+dt/2*k1)[0]; k3=F(x+dt/2*k2)[0]; k4=F(x+dt*k3)[0]; x=x+dt/6*(k1+2*k2+2*k3+k4)
    return 0,out
lo,hi=.3,1.; print('e',e,'b=1:',run(1.,10000)[0],'b=.3:',run(.3,10000)[0])
for _ in range(50):
    m=(lo+hi)/2; r=run(m,12000)[0]
    if r==0: break
    if r>0: hi=m
    else: lo=m
r,o=run(m,12000,True); print('b %.12f'%m)
# K=1/3 profile: homogeneous collapse; compare a(y) through theta: distance measured to the late state of a run and by the three boundary values
for q in o: print('t %.1f a_C %.4f theta_C %+.4f zeta %+.4f'%q[:4])
print('K=1/3: a_C 0.3333 |theta_C| 1.7321 |zeta| 0.5774',flush=True)
