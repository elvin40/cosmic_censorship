"""Tests of asymptotic laws on out/*.json. States: s2B s3B s4C s5B converged; p6 (Newton steps not finished, residual 2.5e-7); y7 approximate."""
import json,numpy as np; from scipy.optimize import brentq,least_squares; from scipy.special import jv,ai_zeros
g=lambda n:json.load(open('out/%s.json'%n)); lL=np.log(2+3**.5); N=['s2B','s3B','s4C','s5B','p6','y7']; R=[g(n) for n in N]; H=np.array([r['H'] for r in R]); la=np.array([r['rates'][0][0] for r in R]); c=np.array([r['Z_over_H'] for r in R])
print('period steps',np.round(2*np.diff(H),4),' (last one is an input)')
al=-ai_zeros(1)[0][0]*2**(-1/3)                                 # j_{nu,1}=nu+al nu^(1/3)
print('\nleading rate: two-parameter laws, fitted on solutions 2-5 and on 3-5, prediction for 6 (%.4f) and 7 (%.4f, approximate)'%(la[4],la[5]))
def bes(p,H): Z=p[0]*H+p[1]; return np.array([1+lL/h*brentq(lambda v:jv(v,z),z-2.55*z**(1/3),z) for z,h in zip(Z,H)])
laws={'A+B/H (isolated leading exponent, homoclinic)':lambda p,H:p[0]+p[1]/H,'A+B H^(-2/3) (first term of the turning-point expansion)':lambda p,H:p[0]+p[1]*H**(-2/3),'Bessel, Z=cH+b':bes}
for nm,f in laws.items():
    for a in (0,1):
        s=least_squares(lambda p:f(p,H[a:4])-la[a:4],[2.1,1.] if 'Bes' in nm else [3.7,-3.]); p=s.x; print('  %-58s fit from %d: p=(%.4f,%.4f) limit %.3f rms %.5f | error of prediction 6: %+.4f 7: %+.4f'%(nm,a+2,*p,1+p[0]*lL if 'Bes' in nm else p[0],np.sqrt((s.fun**2).mean()),*(f(p,H[4:])-la[4:])))
print('\nall rates above 0.4 with the one fitted b (Bessel, c and b of the leading rate, fit from 3): measured minus predicted')
p=least_squares(lambda p:bes(p,H[1:4])-la[1:4],[2.1,1.]).x
for n,r,h in zip(N,R,H):
    Z=p[0]*h+p[1]; nu=np.arange(Z+1,-h/lL,-.02); f=jv(nu,Z); z=np.array([1+lL/h*brentq(lambda y:jv(y,Z),nu[i+1],nu[i]) for i in np.where(f[1:]*f[:-1]<0)[0]]); m=np.array([a for a,b in r['rates'] if abs(abs(b)-1)<1e-6 and a>.7]); print('  ',n,'Z %.2f'%Z,'n of zeros above 0: %d'%(z>0).sum(),np.round(m-z[:len(m)],3))
print('\nlimit of the leading rate from the core curve: 1+(sqrt3/H) int sqrt(dT^2-dx^2) (proper time of the core curve in the flat plateau plane, spacelike parts omitted), and the mean of 1+sqrt(3(k^2-1)_+)')
import sys; from numpy import trapezoid as tz
for n,r in zip(N,R):
    T=np.array(r['curve_T_over_H']); x=np.array(r['curve_rho_over_H']); q=np.diff(T)**2-np.diff(x)**2; k=np.array(r['curve_k']); print('  %s proper time %.3f | 1+c log L %.3f | measured %.3f'%(n,1+3**.5*np.sqrt(np.maximum(q,0)).sum(),1+r['Z_over_H']*lL,r['rates'][0][0]))
G=lambda c:(np.sqrt(c*c-1/lL**2)+np.arccos(-1/lL/c)/lL)/np.pi
print('\nperiod step 4/G(c) if two half waves are added per solution:',np.round(4/G(c),4),'with c+b/H of the fit, c=%.4f: %.4f'%(p[0],4/G(p[0])))
D=[g(n) for n in ('d21B','d31B','d41B','d51B','d61B')]; P=np.array([r['P'] for r in D]); l=np.array([r['rates'][0][0] for r in D]); q=np.polyfit(1/P,l,1); print('\ndrift family (n,1): leading rate =%.3f+%.3f/P, residuals'%(q[1],q[0]),np.round(l-np.polyval(q,1/P),4),'; law A+B P^(-2/3):',np.round(np.polyfit(P**(-2/3),l,1),3),np.round(l-np.polyval(np.polyfit(P**(-2/3),l,1),P**(-2/3)),4)); print('  period steps',np.round(np.diff(P),3),'ratios',np.round(np.diff(P)[1:]/np.diff(P)[:-1],3)); print('  second rates',[round(r['rates'][1][0],3) for r in D])
print('  P(1-kappa)',np.round([r['P']*(1-r['kappa']) for r in D],3))
