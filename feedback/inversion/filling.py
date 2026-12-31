# Poincare-Einstein metrics dr^2+a^2 dO+b^2 dO' (Ric=-4h) on B^3 x S^2, boundary ratio b/a -> 1, then rotation r -> eta+i pi/2 to the
# Lorentzian exterior (-d eta^2+al^2 dO+be^2 dO', Ric=+4) and integration to the second conformal infinity (future cone H).
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def rhs(r,y):
    a,b,p,q=y; m=2*p*q/(a*b)
    return [p,q,a*(4+(1-p*p)/a**2-m),b*(4+(1-q*q)/b**2-m)]
kw=dict(method='DOP853',rtol=1e-13,atol=1e-15)
def interior(b0,r1):
    r=1e-3*min(b0,1); b2=(4*b0+1/b0)/3
    # a = r + a3 r^3: from a''/a+... => (rr constraint) a'''(0): a''/a+b''/b=2 -> 6 a3 = 2-b2/b0
    a3=(2-b2/b0)/6
    y=[r+a3*r**3,b0+b2*r*r/2,1+3*a3*r*r,b2*r]
    s=solve_ivp(rhs,(r,r1),y,**kw); return s.y[:,-1]
R1=6.
def ratio(b0,r1=R1):
    a,b,p,q=interior(b0,r1)
    # remove the O(e^{-2r}) term: (a+p)/2 ~ A e^r (1+O(e^{-4r}))
    return (b+q)/(a+p)-1
if __name__=='__main__':
    g=np.geomspace(3e-5,2,140); v=[ratio(x) for x in g]
    roots=[brentq(ratio,g[i],g[i+1],xtol=1e-15,rtol=1e-13) for i in range(len(g)-1) if v[i]*v[i+1]<0][::-1]
    print('b0 with equal boundary radii:',roots); print('successive (b0 ratio)^2:',[(roots[i]/roots[i+1])**2 for i in range(len(roots)-1)],'expected',np.exp(4*np.pi/15**.5))
    for b0 in roots+[roots[2]*1.2]:
        r1=3.; y=interior(b0,r1).astype(complex)
        s=solve_ivp(lambda th,y:[1j*c for c in rhs(0,y)],(0,np.pi/2),y,**kw); y=s.y[:,-1]
        # a=i al: imaginary part of al measures non-smoothness at N
        al,be,p,q=y/1j; im=max(abs(al.imag/al),abs(be.imag/be))
        Y=[al.real,be.real,p.real,q.real]
        def ex(t,y):
            a,b,p,q=y; m=2*p*q/(a*b); return [p,q,a*(4-(1+p*p)/a**2-m),b*(4-(1+q*q)/b**2-m)]
        ev=lambda t,y:min(y[0],y[1])-1e-4*b0
        ev.terminal=True
        s=solve_ivp(ex,(r1,-7.),Y,events=ev,**kw); a,b,p,q=s.y[:,-1]
        if s.t[-1]>-6.99: print(f'b0={b0:.8g} |Im|={im:.1e} singular before H at eta={s.t[-1]:.4f}'); continue
        rho=(b-q)/(a-p) ; print(f'b0={b0:.8g} |Im|={im:.1e} reaches H: S/R at H={rho:.6f}, y_H=(2/3)(1+R^2/S^2)={2/3*(1+rho**-2):.5f}')
