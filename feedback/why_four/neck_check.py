"""Checks for WHY_FOUR.md. Surfaces of revolution ds^2+f(s)^2 dphi^2, 0<s<S.
(1) mu = lowest eigenvalue of -Lap+K. (2) defect of (4.1) for the middle circle, equal depths a:
    I(a) = int |grad psi|^2+K psi^2 with psi=1-dist/a  must equal  4 l/a - Area(B_a)/a^2  (no cut locus here),
    so mu>=0 forces Area(B_a) <= 4 a l.  (3) numbers used in the text."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from math import pi
def data(kind,e,n=4000):
    S=2*pi if kind=='dumbbell' else pi
    if kind=='cigar': S=pi+2*e           # e = extra length of the cylinder (radius 1)
    h=S/n; s=(np.arange(n)+.5)*h; edge=np.arange(n+1)*h
    if kind=='dumbbell': F=lambda x: np.sqrt(np.sin(x)**2+e**2*np.sin(x/2)**4)
    elif kind=='cigar':  F=lambda x: np.where(x<pi/2,np.sin(x),np.where(x>pi/2+2*e,np.sin(S-x),1.))
    else:                F=np.sin
    f=F(s); g=np.maximum(F(edge),0); g[0]=g[-1]=0
    d=np.diff(F(edge))/h                 # f' at cell centers
    fp=np.empty(n+1); fp[1:-1]=(f[1:]-f[:-1])/h; fp[0]=1; fp[-1]=-1
    Kf=-(fp[1:]-fp[:-1])/h               # K f  (exact Gauss-Bonnet: sum Kf h = 2)
    diag=(g[1:]+g[:-1])/h**2/f+Kf/f; off=-g[1:-1]/h**2/np.sqrt(f[1:]*f[:-1])
    mu=eigh_tridiagonal(diag,off,select='i',select_range=(0,0))[0][0]
    a=S/2; psi=1-abs(s-a)/a; ell=2*pi*F(np.array([a]))[0]
    I=2*pi*h*np.sum(f/a**2+Kf*psi**2); A=2*pi*h*np.sum(f)
    return mu,I,4*ell/a-A/a**2,A/(4*a*ell)
print('kind      par    mu(-Lap+K)   I(a)      4l/a-A/a^2   A/(4 a l)')
for k,e in [('sphere',0),('cigar',5.),('cigar',50.),('dumbbell',2.),('dumbbell',1.),('dumbbell',.5),('dumbbell',.2),('dumbbell',.05)]:
    mu,I,J,r=data(k,e); print(f'{k:9s}{e:6.2f} {mu:11.5f} {I:11.5f} {J:11.5f} {r:9.4f}')
    assert abs(I-J)<2e-2*max(1,abs(J)); assert mu<0 or r<=1.0001
print('\nlowest eigenvalue < 0 whenever A > 4 a l: consistent.')
print('\nhorizon affine length ~ (tc-t)^(1-1/(2a)), kappa=1/(2R), R=a(tc-t), 5D string')
for a in (.0045,.0058): print(a,'power',1-1/(2*a),' curvature*(tc-t)^2 ~ 1/a^2 =',round(1/a**2))
print('\nround hole / string at equal mass M=mu_D r^(D-4) L, length L, radius r=1')
from math import gamma
Om=lambda n:2*pi**((n+1)/2)/gamma((n+1)/2)
for D in (5,6,7):
    for L in (10,100,1000):
        M=(D-3)*Om(D-3)*L/(16*pi); rho=(16*pi*M/((D-2)*Om(D-2)))**(1/(D-3))
        print(D,L,'area ratio hole/string %.2f'%(Om(D-2)*rho**(D-2)/(Om(D-3)*L)),' hole radius/L %.4f'%(rho/L))
