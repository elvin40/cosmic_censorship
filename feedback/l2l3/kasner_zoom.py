"""Normalized curvature energy s*E over P (past of a boundary point) on t = const, Kasner (p1,p2,p3), and the zoom limit in Schwarzschild."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
# null geodesics to O: x_i(1) = c_i * int_0^1 t^{-2p_i} / sqrt(sum c^2 t^{-2p}) dt ; axisymmetric (p1,q,q)
def bdry(c1,c2,p,q,t1=1.):
    f=lambda t,c,e: c*t**(-2*e)/np.sqrt(c1**2*t**(-2*p)+c2**2*t**(-2*q))
    return quad(f,0,t1,args=(c1,p),limit=400)[0], quad(f,0,t1,args=(c2,q),limit=400)[0]
def vol(p,q,n=400):
    # t^{...}: at t=1 volume = pi int rho^2 dx
    a=np.linspace(1e-9,np.pi/2-1e-9,n); a=np.pi/2*(1-np.cos(a))/1.0
    P=np.array([bdry(np.cos(b),np.sin(b),p,q) for b in a]); x,r=P[:,0],P[:,1]
    return 2*np.pi*abs(np.trapezoid(r**2,x))
V=vol(-1/3,2/3); e=8/27
print('Kasner(-1,2,2)/3: coordinate volume of P at t=1: %.4f (BOTH_CONES: 34.0); s*E = %.3f at every s; per unit log scale the spacetime integral is the same'%(V,e*V))
# Schwarzschild M=1: r -> 0. s(r)=int_0^r dr/sqrt(2/r-1); P bounded by null geodesics from (r=0): dt/dr, dphi/dr
def sch(r1):
    s=quad(lambda r:1/np.sqrt(2/r-1),0,r1)[0]
    def pt(a):
        E,L=np.cos(a)*r1**-1.5 , np.sin(a)      # conserved E, L (scaled); g: -dr^2/(2/r-1)+(2/r-1)dt^2+r^2 dphi^2
        # (dr/dl)^2 = E^2+(2/r-1)L^2/r^2
        R=lambda r: np.sqrt(E**2+(2/r-1)*L**2/r**2)
        t=quad(lambda r:E/(2/r-1)/R(r),0,r1,limit=400)[0]; ph=quad(lambda r:L/r**2/R(r),0,r1,limit=400)[0]
        return t,ph
    a=np.linspace(0,np.pi/2,300); P=np.array([pt(b) for b in a]); t,ph=P[:,0],np.minimum(P[:,1],np.pi)
    vol=2*np.sqrt(2/r1-1)*r1**2*2*np.pi*np.trapezoid(1-np.cos(ph),-t[::1])*(1) if False else 2*np.sqrt(2/r1-1)*r1**2*2*np.pi*abs(np.trapezoid(1-np.cos(ph),t))
    return s, s*vol*6/r1**6
for r1 in (.3,.1,.03,.01,.003,.001):
    s,x=sch(r1); print(f'Schwarzschild interior M=1, slices r=const, P of one boundary point: r={r1:g} s={s:.3e} s*E_P={x:.3f}')
