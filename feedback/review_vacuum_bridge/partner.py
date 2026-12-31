"""Order of the rate-4/3 partner of the 2/3 mode at Kasner (-1,2,2)/3, from the odd (Regge-Wheeler) equation
 Psi_{r*r*}+kx^2 Psi+(1/r)(K^2/r^2-3/r^3)Psi=0 (units 2M=1, d/dr*=-(1/r)d/dr), Psi ~ c_- r^{-1} (mode) or r^3.
 L(k) = K^2 |c_-| for a wave of unit amplitude at r=1, K=|k_perp|. The coefficient functional is bounded on H^k x H^{k-1} iff
 int L^2 |k|^{-2k} d^3k < oo."""
import numpy as np
from scipy.integrate import solve_ivp
def L(kx,K):
    Om=np.hypot(kx,K); r0=1e-3*min(1/max(kx,1e-9)**.5,1/K**2,1)        # l=log r; Psi_r* = -(1/r^2) Psi_l
    # row functional: integrate the solution that is pure r^3 at r0 (subdominant) and take the Wronskian with unit data at r=1
    f=lambda l,y:[y[1],2*y[1]-np.exp(4*l)*(kx**2+K**2*np.exp(-3*l)-3*np.exp(-4*l))*y[0]]
    s=solve_ivp(f,[np.log(r0),0],[r0**3,3*r0**3],rtol=1e-9,atol=0,method='DOP853')
    a,b=s.y[:,-1]                                                         # W[Psi,A]=r^{-2}(Psi A_l-Psi_l A) const =4 c_-
    return K*K*np.hypot(b/4,Om*a/4)                                       # sup over |Psi|^2+|Psi_r*|^2/Om^2=1
print('bulk direction kx=K: expected L ~ k^{-3/2}')
v=[L(k,k) for k in (10,20,40,80,160)]; print(v,'exponents',np.diff(np.log(v))/np.log(2))
print('pole region K=a kx^{1/4}: expected L ~ k^0')
for a in (.5,1,2): v=[L(k,a*k**.25) for k in (1e2,1e3,1e4)]; print(a,v)
print('I(kx)=int L^2 K dK over K<kx: expected kx^{1/2}; so bounded iff -2k+1/2<-1, k>3/4')
def I(kx):
    q=np.linspace(np.log(.02*kx**.25),np.log(kx),160); g=np.array([L(kx,np.exp(z))**2*np.exp(2*z) for z in q]); return ((g[1:]+g[:-1])/2*np.diff(q)).sum()
v=[I(k) for k in (30,100,300,1000)]; print(v,'exponents',np.diff(np.log(v))/np.diff(np.log([30,100,300,1000])))
w=lambda k:1+max((.5-k)*(1-p) for p in(-1/3,2/3))
for name,rho,s,old in(('2/3',4/3,.25,-.5),('1/3',5/3,0,-1.5),('0 (twist, quadratic)',2,-1,-2.5)): print(f'partner of mode {name}: rate {rho:.4f}; in H^s for s<{s} (file: {old}); omega(s)={w(s):.4f} >= rate: {w(s)>=rho-1e-12}')
