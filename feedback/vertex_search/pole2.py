"""Series at the pole. (1) rotation only, h=0: which condition on f? (2) general h=m th+..."""
import sympy as sp,pickle
from sympy import *
th=symbols('theta'); E=[sympify(sp.sympify(e)) if 0 else eval(e) for e in pickle.load(open('pole_eq.pkl','rb'))]
N=5
def ser(name,pows): 
    c={p:symbols(f'{name}{p}') for p in pows}; return sum(c[p]*th**p for p in pows),c
def solve_series(hpow,sub={}):
    R,_=ser('r',(3,5)); R=th+R
    H,hc=ser('h',hpow); FF,fc=ser('f',(0,2,4)); 
    U={'H1':ser('H',(0,2,4)),'X1':ser('p',(1,3)),'X2':ser('q',(2,4)),'a':ser('a',(0,2)),'t':ser('t',(2,)),'u':ser('u',(2,))}
    S={'r':R,'h':H,'f':FF,**{k:w[0] for k,w in U.items()}}
    out=[]
    for e in E:
        x=e.subs({Function(k)(th):sympify(w).subs(sub) for k,w in S.items()}).doit()
        x=series(together(x),th,0,5).removeO(); out.append(expand(x))
    return out,U
def run(hpow,sub,hsub):
    H=sum(symbols(f'h{p}')*th**p for p in hpow).subs(hsub) if hpow else S(0)
    R=th+symbols('r3')*th**3+symbols('r5')*th**5; FF=symbols('f0')+symbols('f2')*th**2+symbols('f4')*th**4
    P={'H1':(0,2,4),'X1':(1,3),'X2':(2,4),'a':(0,2),'t':(2,),'u':(2,)}
    D={'r':R,'h':H,'f':FF,**{k:sum(symbols(f'{k}_{p}')*th**p for p in w) for k,w in P.items()}}
    eqs=[]
    for tag,e in zip(('ll','l2','l3','22','23','33'),E):
        x=series(together(e.subs({Function(k)(th):w for k,w in D.items()}).doit()),th,0,5).removeO().expand()
        kmax={'ll':2,'l2':1,'l3':2+0,'22':2,'23':3,'33':4}[tag]
        for k in range(0,kmax+1):
            c=x.coeff(th,k)
            if c!=0: eqs.append((tag,k,factor(c)))
    return eqs

def show(eqs):
    sol={}
    for tag,k,c in eqs:
        c=factor(simplify(c.subs(sol))); c=numer(together(c))
        c=factor(c)
        if c==0: continue
        unk=[x for x in c.free_symbols if '_' in str(x)]
        if not unk: print('  CONSTRAINT',tag,'order',k,':',c); continue
        x=sorted(unk,key=lambda z:(-int(str(z).split('_')[1]),str(z)))[0]; val=factor(solve(c,x)[0]); sol={p:factor(q.subs(x,val)) for p,q in sol.items()}; sol[x]=val; print('  ',tag,k,x,'=',val)
print('rotation only: Y=f d_phi'); show(run((),{},{}))
print('general m'); show(run((1,3),{},{}))
