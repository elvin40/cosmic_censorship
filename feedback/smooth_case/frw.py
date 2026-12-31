"""Homogeneous collapse (k^2=1/3) as interior: spectrum of the exact linearized Bondi flow (generator from delay_direction/lib.lin) and the invariant
E = 1-(1-mu)(zeta-theta)^2/(4|zeta theta|). FRW: a^2=|eta|, phi=-(sqrt3/2)log|eta|. Slice u=const: |eta|=1-r, area=(1-r)^.5 r, cone r=1/2, u*-u=2/3."""
import sys; sys.path[:0]=['../delay_direction','..']
from lib import *
from scipy.optimize import brentq
Rc=.5**1.5; kT=Rc/(2/3)                                   # dT/dtau, dtau=du/Rc
def back(N):
    o=Ops(N); r=np.array([0]+[brentq(lambda s:s*np.sqrt(1-s)-x*Rc,0,.5,xtol=1e-16) for x in o.x[1:-1]]+[.5])
    # h = phi + R dphi/dR, dphi/dr=(sqrt3/2)/(1-r) along the slice, dR/dr=(1-3r/2)/sqrt(1-r)
    h=-(np.sqrt(3)/2)*np.log(1-r)+(np.sqrt(3)/2)*r/(1-1.5*r); return o,r,h
def full(o,h):                                            # mu, theta, zeta, E on x>0, analytic in h
    b=o.B@h; th=o.x*b; g=np.exp(o.J@(o.x*b*b)); gb=o.A@g; ht=0.5*((gb-o.x*gb[-1])*(o.D@h)+o.x*(o.B@g)*b)
    x=o.x[1:]; ph_u=(o.A@ht)[1:]+0.5*x*gb[-1]*b[1:] ; ze=(ph_u-gb[1:]/2*b[1:])*x/(-gb[1:]/2)      # ph_x=theta/x=b ; first term undoes the grid motion
    m=(1-gb/g)[1:]; t=th[1:]; return m,t,ze,1+(1-m)*(ze-t)**2/(4*ze*t)
if __name__=='__main__':
    for N in (24,32,48,64,96):
        o,r,h=back(N); k,a,K=lin(o,h,np.eye(N),(1,1,1)); m,t,ze,E=full(o,h)
        w,V=np.linalg.eig(K/kT); i=np.argsort(-w.real)
        print('N',N,'dh/dT-1/sqrt3 max %.1e'%abs(k/kT-1/np.sqrt(3)).max(),'mu error %.1e'%abs(m-(r[1:]/(2*(1-r[1:])))**2).max(),'E %.1e'%abs(E).max(),'mu(cone) %.4f'%m[-1])
        print('   eigenvalues',np.round(w[i][:10],4))
        for lam in (1,-4/3,-8/3):
            j=np.argmin(abs(w-lam)); v=V[:,j].real; dE=full(o,h+1e-30j*v)[3].imag/1e-30; rr=r[1:]
            print('   mode %.4f: max|dE|/max|dh| %.2e'%(w[j].real,abs(dE).max()/abs(v).max()), '' if lam>0 else 'dE/r^2 normalized at cone: '+str(np.round((dE/rr**2/(dE[-1]/rr[-1]**2))[[N//8,N//4,N//2,3*N//4]],4)))
