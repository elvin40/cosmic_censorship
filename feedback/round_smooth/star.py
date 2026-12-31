"""Static solution with phi = c*t + psi(r), regular center, of the Bondi equations
 h_u - (gb/2) h_r = (g-gb)*theta/(2r), g_r = g*theta^2/r, (r gb)_r = g   [EXIT_ECHO (2.1)].
theta = c r/gb. Checks: (1) exact identity, (2) a -> 1 at large r, (3) a on the past cone of a
regular central point: a -> 1 to the past, 0 to the future."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
r,c=sp.symbols('r c',positive=True); G=sp.Function('G')(r); B=sp.Function('B')(r)
th=c*r/B
sub={sp.diff(B,r):(G-B)/r}
h_r=th/r+sp.diff(th,r).subs(sub)
print('residual of h_u-(gb/2)h_r-(g-gb)theta/(2r):',sp.simplify(c-B/2*h_r-(G-B)*th/(2*r)))
# Wyman state gb=c r, g=2 c r: residuals of the two cone equations
g0,b0=2*c*r,c*r
print('Wyman residuals:',sp.simplify(sp.diff(g0,r)-g0*(c*r/b0)**2/r),sp.simplify(sp.diff(r*b0,r)-g0),'a=',sp.simplify(g0/b0-1))
def f(s,y): # s=log r, c=1; y=(log g, log gb, u): past cone of (u=0,r=0): dr/du=-gb/2 -> du/ds=-2r/gb
    g,b=np.exp(y[0]),np.exp(y[1]); R=np.exp(s); return [(R/b)**2,(g-b)/b,-2*R/b]
s=np.linspace(-12,25,400)
for tol in (1e-9,1e-11):
    S=solve_ivp(f,(s[0],s[-1]),[0,0,0],t_eval=s,rtol=tol,atol=tol)
    a=np.exp(S.y[0]-S.y[1])-1
    print('tol',tol,'a at log r =',[(round(float(s[i]),1),round(float(a[i]),6)) for i in (0,100,130,160,200,260,330,399)],'max a',a.max().round(5))
    m=s>3; w=a[m]-1; z=np.where(w[1:]*w[:-1]<0)[0]; print('sign changes of a-1 at log r:',np.round(s[m][z],2))
assert abs(a[-1]-1)<1e-3
# mean of a over the window [0,L] in log r tends to 1
for L in (5,10,20): print('mean of a on 0<log r<',L,np.trapezoid(a[(s>0)&(s<L)],s[(s>0)&(s<L)])/L)
