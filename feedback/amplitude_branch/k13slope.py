"""K=1/3 in closed form: slope = int J dW_x / int J dh, J=s^2(1-s)^(-1/2), x=s sqrt(2-s); sign of the integrands"""
from mpmath import *; mp.dps=25
th=lambda s:sqrt(3)*s/(4-3*s); X=lambda s:s*sqrt(2-s); dX=lambda s:(4-3*s)/(2*sqrt(2-s)); g=lambda s:4*(2-s)**1.5/(3*(4-3*s)); Lg=lambda s:2*log(g(s))
c=quad(lambda s:g(s)*Lg(s)*dX(s),[0,1]); print('int G',quad(lambda s:g(s)*dX(s),[0,1]))
be=lambda s:quad(lambda u:g(u)*(Lg(u)-c)*dX(u),[0,s])/X(s) if s>1e-9 else Lg(mpf(0))*g(0)-c*g(0)
# W_x=(be th)_x+be th/x ; be_x=(G(Gam-c)-be)/x
dth=lambda s:4*sqrt(3)/(4-3*s)**2/dX(s)
def Wx(s): b=be(s); return (g(s)*(Lg(s)-c)-b)/X(s)*th(s)+b*dth(s)+b*th(s)/X(s)
dh=lambda s:4*sqrt(3)/(4-3*s)**2+sqrt(3)/(2*(2-s)); J=lambda s:s*s/sqrt(1-s)
mp.dps=20
num=quad(lambda u:2*(1-u*u)**2*diff(Wx,1-u*u),[mpf('1e-4'),.5,.99],maxdegree=4); den=quad(lambda u:2*(1-u*u)**2*dh(1-u*u),[0,1]); print('slope',nstr(num/den,8),'num',nstr(num,8),'den',nstr(den,8)); print('sign of dW_x/ds:',[nstr(diff(Wx,mpf(k)/10),4) for k in range(1,10)])
