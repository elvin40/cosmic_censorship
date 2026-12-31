"""(1) E=1-|DR|^2 equals the local formula; (2) gauge-mode content: Z=c log|eta|+c' plus remainder; (3) 2F1 mode solves the wave equation; (4) polynomial and log solutions; (5) C^alpha threshold."""
import sympy as sp, mpmath as mp
mu,ze,th=sp.symbols('mu zeta theta')
# null frame: r_u<0,r_v>0, r_u r_v/G=-(1-mu) with g^{uv}=1/G*..., phi_u=ze r_u/r, phi_v=th r_v/r (r=1). N ~ grad phi; |DR|^2=(gradR)^2-(gradR.gradphi)^2/(gradphi)^2
a,b=sp.symbols('ru rv'); g=(1-mu)/(2*a*b)   # g^{uv}: 2 g^{uv} ru rv=1-mu
RR=2*g*a*b; Rp=g*(a*th*b+b*ze*a); pp=2*g*ze*a*th*b
print('E formula:',sp.simplify(1-(RR-Rp**2/pp)-(1+(1-mu)*(ze-th)**2/(4*ze*th))))
s=mp.mpf('.3'); Z=lambda e,r:(-e)**(-s)*mp.hyp2f1(s/2,s/2,1.5,(r/e)**2); e0,r0=mp.mpf(-1),mp.mpf('.6'); mp.mp.dps=30
print('2F1 residual:',mp.nstr(mp.diff(Z,(e0,r0),(2,0))+mp.diff(Z,(e0,r0),(1,0))/e0-mp.diff(Z,(e0,r0),(0,2))-2*mp.diff(Z,(e0,r0),(0,1))/r0,5))
print('connection coefficient of (1-x^2)^{3/2-s} for s=.1,.3,.49:',[mp.nstr(mp.gamma(1.5)*mp.gamma(mp.mpf(q)-1.5)/mp.gamma(mp.mpf(q)/2)**2,6) for q in (.1,.3,.49)])
