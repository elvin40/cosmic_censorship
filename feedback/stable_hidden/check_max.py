"""Checks of Section 4.2: exact flat identities, L d0 formula, and 0<=eta<=al d0, d<=sin^2F on computed solutions."""
import sympy as sp
F,d,al=sp.symbols('F d alpha',positive=True); s,c=sp.sin(F),sp.cos(F); d0=2*c*(1-c)
print('flat d0,P=sinF solve the system:',sp.simplify(sp.diff(d0,F)-2*(sp.sin(2*F)-s)),sp.simplify(s*sp.sin(2*F)/d0-1-c))
L=lambda u:-sp.diff(u,F,2)/2+sp.sin(2*F)/(2*d)*sp.diff(u,F)+(sp.sin(2*F)*s/(d*d0)+2*al)*u
print('L d0-(c-2cos2F+sin^2 2F/d+2al d0)=',sp.simplify(L(d0)-(c-2*sp.cos(2*F)+sp.sin(2*F)**2/d+2*al*d0)))
# zeta=(1-c)^2-eta=sin^2F-d : -zeta''/2+sin2F/(2d) zeta'+[V+2al-(1-c)(1+2c)/d]zeta=0, bracket=2al+2c^2/d
u=(1-c)**2; res=L(u)-2*al*u-(1-c)*(1+2*c)*(s**2/d-1); print('zeta identity',sp.simplify(res),' bracket',sp.simplify(sp.sin(2*F)*s/(d*d0)-(1-c)*(1+2*c)/d-2*c**2/d))
import sys; sys.path.insert(0,'../stable_naked'); import hom,numpy as np
G=hom.Grid(10,14); v=hom.newton(G,hom.flat_start(G),0.,1.)
for a in (.03,.0688,.1,.15,.2,.25,.3):
    v=hom.newton(G,v,a,1.); f,g,A,_=v[:4*G.N].reshape(4,-1); dd=(A-1+2*a*np.sin(f)**2)/a; e=dd-2*np.cos(f)*(1-np.cos(f)); m=(f>.05)&(f<1.55)
    print(a,'eta/(al d0) range on F in (.05,1.55): %.4f %.4f'%tuple(np.sort((e/(a*2*np.cos(f)*(1-np.cos(f))))[m])[[0,-1]]),'min(sin^2F-d) %.2e'%(np.sin(f)**2-dd)[m].min(),'P0 %.6f, bounds 1, %.3f'%(g[-1]*A[-1],1+a))
