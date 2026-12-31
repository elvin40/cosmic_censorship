import sdp2,cvxpy as cp
from sdp2 import *
def go2(which,Ls,slack,Fv=('U','b','p','m','s0','s1')):
    N=3-which;f={M:cp.Variable() for M in mons(Fv)};con=[];PS=[];MU=[(q,var(q)) for q in QUAD];lv=['U','b'];ep=cp.Variable()
    I=p*(s0+U*U-m)+h*(U*U*U*U) if which==0 else 2*p*(s1-U*b)
    t={q:[cp.Constant(x)] for q,x in I.items()}
    for M,c in f.items():
        for q,x in (Po({M:N})+flow(M)).items(): t.setdefault(q,[]).append(x*c)
    for q,x in slack.items(): t.setdefault(q,[]).append(-x*ep)
    pos(t,con,PS,'D',True,MU,lv)
    for nm,L,z in Ls:
        t={q:[cp.Constant(x)] for q,x in L.items()}
        for M,c in f.items(): t.setdefault(M,[]).append(-c)
        pos(t,con,PS,nm,False,MU+([('z',z)] if z else []),lv)
    con.append(ep<=1);pr=cp.Problem(cp.Maximize(ep),con);pr.solve(solver='CLARABEL');return pr.status,ep.value
d=s0-m;S1=p*(g*g+U*U);S2=p*U*U;S3=G*g*g+G*U*U;S4=(p+U*U)*(p+g*g+s0+s1+U*U+m)
