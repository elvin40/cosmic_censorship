"""Storage-function semidefinite programs for F0>=0 and F1>=0 (SQRTS.md 3). Scaled states at distance d on [0,1]: U=J/d,b=B/d^2,g=gamma(d),P=p,m=N/d^3,s0=S0/d^3,s1=S1/d^2.
Find v (degree 4) with  I + n v + v' >= 0 (n=3 for F0, 2 for F1) and  L - v >= 0, L = lower bound of the outer integral."""
import sys,itertools,numpy as np,cvxpy as cp;sys.path.insert(0,'../w4_proof');from sdp1 import V,ix,mono,mul,add,sc,v,one,flow,Fmons,name,U,b,g,P,m,s0,s1
UU=mul(U,U);h=sc
T=[[s0,s1,add(h(.5,UU),h(-.5,m)),add(U,h(-1,b))],[s1,add(P,UU),h(.5,UU),U],[add(h(.5,UU),h(-.5,m)),h(.5,UU),m,b],[add(U,h(-1,b)),U,b,one]]
Q=[P,m,s0,s1]+[UU,mul(U,b),mul(b,b)]
def pos(terms,con,PS,tag,gam,mults):
    """terms: monomial->list of cvxpy exprs. impose = certified nonnegative"""
    lin=[U,b]+([g] if gam else []);w=Q+([mul(g,U),mul(g,b),mul(g,g)] if gam else [])
    B4=[(f,l) for f in range(3) for l in lin]+[(3,q) for q in w];B2=[(f,one) for f in range(3)]+[(3,l) for l in lin]
    def gram(B,mult,nm):
        n=len(B);X=cp.Variable((n,n),PSD=True);PS.append((tag+nm,B,mult,X))
        for i in range(n):
            for j in range(n):
                for k,x in mul(mult,mul(T[B[i][0]][B[j][0]],mul(B[i][1],B[j][1]))).items(): terms.setdefault(k,[]).append(-x*X[i,j])
    gram(B4,one,'1')
    for nm,z in mults: gram(B2,z,nm)
    for x,y in itertools.combinations_with_replacement([P,m,s0,s1],2):
        c=cp.Variable(nonneg=True);PS.append((tag+'prod',(x,y),None,c))
        for k,q in mul(x,y).items(): terms.setdefault(k,[]).append(-q*c)
    for k,l in terms.items(): con.append(cp.sum(cp.hstack(l))==0 if len(l)>1 else l[0]==0)
def go(which,Fv=('U','b','P','m','s0','s1'),solver='CLARABEL',drop=()):
    MU=[('P',P),('s0',s0),('s1',s1),('m',m)];con=[];PS=[];n=3-which;eps=cp.Variable()
    f={M:cp.Variable() for M in Fmons(Fv) if name(M) not in drop}
    I=add(mul(P,add(s0,UU,sc(-1,m))),sc(.5,mul(UU,UU))) if which==0 else sc(2,mul(P,add(s1,sc(-1,mul(U,b)))))
    t={k:[cp.Constant(x)] for k,x in I.items()}
    for M,c in f.items():
        for k,x in add(sc(n,{M:1.}),flow(M)).items(): t.setdefault(k,[]).append(x*c)
    # slack: want strict; subtract eps*P*(g^2+U^2)
    for k,x in mul(P,add(mul(g,g),UU)).items(): t.setdefault(k,[]).append(-x*eps)
    pos(t,con,PS,'D',True,MU)
    if which==0:
        d=add(s0,sc(-1,m));Ls=[('L1',mul(d,P),d),('L2',mul(d,add(P,UU)),sc(-1,d))]
    else: Ls=[('L1',mul(P,add(P,sc(2,s1),sc(-1/8,mul(b,b)),sc(-1,mul(U,b)))),None)]
    for nm,L,z in Ls:
        t={k:[cp.Constant(x)] for k,x in L.items()}
        for M,c in f.items(): t.setdefault(M,[]).append(-c)
        pos(t,con,PS,nm,False,MU+([('z',z)] if z else []))
    con.append(eps<=1);pr=cp.Problem(cp.Maximize(eps),con);pr.solve(solver=solver)
    return pr.status,eps.value,{name(M):float(c.value) for M,c in f.items()} if eps.value is not None else None,PS
if __name__=='__main__':
    for w in (1,0):
        s,e,f,_=go(w);print('F%d'%w,s,e,{k:round(x,4) for k,x in (f or {}).items() if abs(x)>1e-3},flush=True)
