"""Algebraically special family with Killing field d_sigma:
g = D(dx^2+dy^2)+(ds+B)(dr+W)+((r+k*S)/D)(ds+B)^2, D=r^2+S^2, W=-(S_y dx-S_x dy), dB=-4 S dx^dy.
Find k for S = eps*rho^2 + harmonic; then general harmonic part."""
import sympy as sp
from lib import *
r,x,y,s=X=sp.symbols('r x y s',real=True); k,e,a,b=sp.symbols('k e a b',real=True)
def metric(S,k):
    D=r**2+S**2; W=[0,-sp.diff(S,y),sp.diff(S,x),0]
    # B = B_y dy, d_x B_y = -4 S
    By=sp.expand(sp.integrate(-4*S,(x,0,x))); l=[0,0,By,1]; dr=[1,W[1],W[2],0]
    return sp.Matrix(4,4,lambda i,j:(D if i==j and i in(1,2) else 0)+sp.Rational(1,2)*(l[i]*dr[j]+l[j]*dr[i])+(r+k*S)/D*l[i]*l[j])
if __name__=='__main__':
    Q=sp.Rational; p=dict(zip(X,[Q(1,2),Q(1,3),Q(2,5),0]))
    S=Q(1,2)*(x**2+y**2)          # eps=1/2
    g0,gi,Rm=riemann_at(metric(S,k),X,p); Rc=ricci(gi,Rm); print('eps=1/2, solve for k:',sp.solve([sp.numer(sp.together(z)) for z in Rc if z!=0],k))
    for S,kk,n in [(x**2-y**2,0,'harmonic quadratic'),(x**3-3*x*y**2+x*y-7*x+2,0,'harmonic cubic+lower')]:
        g0,gi,Rm=riemann_at(metric(S,kk),X,p); print(n,'Ric=0',ricci(gi,Rm)==sp.zeros(4,4),'Kret',kretsch(gi,Rm))
