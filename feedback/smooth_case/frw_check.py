"""Checks of the wave equation for the curvature perturbation R: R_ee+R_e/e=R_rr+2R_r/r, E=-2 r R_r (linear). (a) exact solutions of degree 2, 4, 6 and the logarithmic one;
(b) decay of E for smooth perturbations; (c) homogeneous collapse has h_R>0, h_RR>0 up to the cone; (d) decay of k_eff-1/sqrt3 in nonlinear collapse."""
from frw import *; from scipy.linalg import expm; import sympy as sp
N=64;o,r,h=back(N);k,a,K=lin(o,h,np.eye(N),(1,1,1));L=K/kT; M=np.array([full(o,h+1e-30j*e)[3].imag/1e-30 for e in np.eye(N)]).T
e_=1-r[1:]; x=r[1:]
E2=-2*x*(2*x); E4=-2*x*(4*x**3+10*x*e_**2)              # R=r^2+3/2 eta^2 ; R=r^4+5r^2eta^2+15/8 eta^4
al,be,ga=sp.symbols('al be ga');R,H=sp.symbols('r e',positive=True)
def solve_deg(n):
    c=sp.symbols('c1:%d'%(n+1)); f=R**(2*n)+sum(c[j]*R**(2*n-2*j-2)*H**(2*j+2) for j in range(n)); q=sp.expand(sp.diff(f,H,2)+sp.diff(f,H)/H-sp.diff(f,R,2)-2*sp.diff(f,R)/R); return f.subs(sp.solve(sp.Poly(q,R,H).coeffs(),c,dict=True)[0])
A,B=sp.symbols('A B'); lg=(R**2+sp.Rational(3,2)*H**2)*sp.log(H)+A*R**2+B*H**2; q=sp.expand(sp.diff(lg,H,2)+sp.diff(lg,H)/H-sp.diff(lg,R,2)-2*sp.diff(lg,R)/R); lgs=lg.subs(sp.solve(q,B,dict=True)[0]).subs(A,0); assert sp.simplify(q.subs(A,0).subs(sp.solve(q.subs(A,0),B,dict=True)[0]))==0
def test(name,Et,resid): 
    v=np.linalg.lstsq(M,Et,rcond=1e-11)[0]; print('  %-10s fit of E %.1e, residual of the evolution equation %.1e'%(name,abs(M@v-Et).max()/abs(Et).max(),abs(M@(L@v)-resid).max()/abs(resid).max()))
print('(a)')
for n in (1,2,3):
    f=solve_deg(n); E=sp.lambdify((R,H),-2*R*sp.diff(f,R)); test('degree %d'%(2*n),E(x,e_),-(4*n/3)*E(x,e_))
El=sp.lambdify((R,H),-2*R*sp.diff(lgs,R)); test('log',El(x,e_),-4/3*El(x,e_)-(2/3)*(-4*x**2))     # d/dT eta=-(2/3) eta
wrong=-2*x*(4*x**3+8*x*e_**2); test('control: wrong coefficient',wrong,-(8/3)*wrong)
print('(b) max|E| e^{4T/3}/(1+T) for three smooth perturbations'); 
for nm,v in (('bump',np.exp(-((o.x-.4)/.15)**2)),('cos 9x',np.cos(9*o.x)),('x^3',o.x**3)):
    print('  ',nm,[round(float(abs(M@(expm(T*L)@v)).max()*np.exp(4*T/3)/(1+T)),3) for T in (0,1,2,4,6,8)])
s=sp.symbols('s',positive=True); hh=-sp.log(1-s)+s/(1-3*s/2); Rr=(1-3*s/2)/sp.sqrt(1-s); h1=sp.factor(sp.simplify(sp.diff(hh,s)/Rr)); h2=sp.factor(sp.simplify(sp.diff(h1,s)/Rr)); print('(c) h_R =',h1,'\n    h_RR =',h2)
print('(d)'); import attract; attract.TOL=1e-9; attract.CF=6.; ps=float(np.load('../crit_200_0.35_3.0.npz')['a']); oo=attract.Ops(128)
for f in (1.1,1.5):
    LL=np.array(attract.run(('g',attract.gauss(3.*oo.x,ps*f,w=.35),3.,128))[2]); y=abs(LL[:,2]); T=np.log(y*np.sqrt(3)); er=abs(LL[:,3])-3**-.5
    print('  p/p*=%.1f'%f,'(T, error, error e^{4T/3}/T):',[(q,float('%.2e'%er[i]),round(float(er[i]*np.exp(4*q/3)/q),2)) for q in (4,5,6,7,8) for i in [np.argmax(T>=q)]])
