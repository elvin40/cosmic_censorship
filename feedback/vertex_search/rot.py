"""Y=f(th) d_phi: the cone equations are algebraic in the transversal unknowns. Solve them; expand at the pole."""
import pickle; from sympy import *
th=symbols('theta'); E=[eval(e) for e in pickle.load(open('pole_eq.pkl','rb'))]
F={k:Function(k)(th) for k in ('r','h','f','H1','X1','X2','a','t','u')}
E=[e.subs(F['h'],0).doit() for e in E]; r,f=F['r'],F['f']
# take f'=w free
S1=solve(E[0],F['H1'])[0]; e2=E[1].subs(F['H1'],S1).doit(); 
sx2=solve(E[2],F['X2'])[0]; S1=S1.subs(F['X2'],sx2); print('kappa: H1=',factor(simplify(S1)))
e2=E[1].subs(F['H1'],S1).subs(F['X2'],sx2).doit(); sx1=solve(e2,F['X1'])[0]; 
rest=[simplify(e.subs(F['H1'],S1).subs(F['X2'],sx2).subs(F['X1'],sx1).doit()) for e in E[3:]]
for e in rest: print('has derivatives of transversal unknowns:',any(e.has(Derivative(F[k],th)) for k in ('a','t','u')))
tr=simplify(rest[0]+rest[2]/r**2); tf=simplify(rest[0]-rest[2]/r**2); od=simplify(rest[1]/r)
print('tracefree 1:',factor(tf)); print('tracefree 2:',factor(od)); print('trace:',factor(tr))
sph=lambda e:simplify(e.subs(r,sin(th)).doit())
w=Function('f')(th)
sol=solve([sph(tr),sph(tf),sph(od)],[F['a'],F['t'],F['u']],dict=True)[0]
f2,f4,f6=symbols('f2 f4 f6'); P=f2*th**2+f4*th**4+f6*th**6
for k in ('a','t','u'): 
    q=together(sol[F[k]].subs(w,P).doit()); print(k,'at the pole, f=f0+f2 th^2+..:',factor(series(q,th,0,1).removeO()))
eps=symbols('epsilon',positive=True)
for k in ('a','t','u'): print(k,'for f=eps cos th:',factor(simplify(sol[F[k]].subs(w,eps*cos(th)).doit())))
