"""Master equation on the threshold background (not self-similar): Bondi form d_u(Z X_r)=d_r(Z(gb X_r-X_u)), Z=r^2(gb phi_r/phi_u-1)^2, X=dphi-dm/(r^2 A), A=(gb phi_r-phi_u)/g.
Perturbation from the validated linearized evolution. Control: Z with a wrong power of r."""
import sys; sys.path[:0]=['../delay_direction','..']; sys.dont_write_bytecode=True
import numpy as np
from spectrum import *
B=BG('200_0.35_3.0',128)
def fields(o,R,h,d,r):
    e=1e-30; hh=h+1j*e*d; b=o.B@hh; g=np.exp(o.J@(o.x*b*b)); gb=o.A@g; ph=o.A@hh; ht=(0.5*gb*(o.D@hh)+0.5*o.x*(o.B@g)*b)/R; pu=o.A@ht; pr=b/R
    # ht at fixed r: (gb h_x/2+(g-gb)(h-phi)/(2x))/R ; (g-gb)/x=o.B@g, (h-phi)/x=b -> x*(B g)*b/2
    m=o.x*R/2*(1-gb/g); E=lambda f:o.ev(f,r/R); A=((gb*pr-pu)/g).real
    return E(ph.imag/e),E(m.imag/e),E(A),E(pu.real),E(pr.real),E(gb.real)
def test(T0,rel):
    C,h,R,u,Tb=state(B,B0S,T0,96); o=C.o; D=(np.cos(3*o.x)+o.x**2)[:,None]; out=march(C,h,R,u,Tb+.02,D=D,store=1,trim=False,cf=4.)[1]
    i=len(out)//2; w=out[i-3:i+4]; us=np.array([s[0] for s in w]); rc=float(C.rc(-np.log(C.us-us[3]))); r=rc*np.linspace(rel[0],rel[1],41); F=[fields(o,s[1],s[2],s[3][:,0],r) for s in w]
    t=us-us[3]; Vd=lambda v:np.linalg.lstsq(np.vander(t/t[-1],7,increasing=True),np.array(v),rcond=None)[0]
    y=2*(r-r[0])/(r[-1]-r[0])-1; P=lambda f:np.polynomial.chebyshev.Chebyshev.fit(r,f,24)
    X=[f[0]-f[1]/(r*r*f[2]) for f in F]; q=lambda pw,f:r**pw*(f[5]*f[4]/f[3]-1)**2; res=[]
    for pw in (2,1,3):
        Z=[q(pw,f) for f in F]; Xr=[P(x).deriv()(r) for x in X]; Xu=Vd(X)[1]/t[-1]; a=Vd([z*x for z,x in zip(Z,Xr)])[1]/t[-1]; b=P(Z[3]*(F[3][5]*Xr[3]-Xu)).deriv()(r); s=slice(4,-4); res.append(abs((a-b)[s]).max()/max(abs(a[s]).max(),abs(b[s]).max()))
    f=F[3]; print('T %.2f r/rc %s: residual Z~r^2 %.1e | control r^1 %.1e r^3 %.1e | phi_u, A one sign: %s'%(Tb,rel,*res,(abs(np.sign(f[3]).sum())==41,abs(np.sign(f[2]).sum())==41)),flush=True)
B0S=bgrun('200_0.35_3.0',128,Tend=6.5)[1]
def zeros(T0):
    C,h,R,u,Tb=state(B,B0S,T0,96); o=C.o; y=np.linspace(1e-3,1,4000)*R; f=fields(o,R,h,h,y); z=lambda v:np.round(y[:-1][v[1:]*v[:-1]<0]/R,3); hx=o.D@h; b,g,gb=o.geo(h); hu=o.ev(0.5*gb*hx+0.5*o.x*(o.B@g)*b,y/R)
    G=y*abs(f[5]*f[4]/f[3]-1); return Tb,z(f[3]),z(f[2]),z(hu)
print('zeros on (0,r_c): T | phi_u at fixed r (poles of Z) | <dr,dphi> (zeros of Z) | d_u h')
for T0 in np.arange(4,4+HE,HE/16): print('%.3f'%zeros(T0)[0],*zeros(T0)[1:],flush=True)
for T0 in (4.1,4.5,4.9,5.3): 
    for rel in ((.1,.2),(.25,.33),(.45,.6),(.75,.95)): test(T0,rel)
