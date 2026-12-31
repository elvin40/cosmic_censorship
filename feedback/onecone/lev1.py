"""Pure level l=1: be2*(KK1 - c(e+JJ)) + ydot-2y >= 0. And coupled levels 0,1 / 0..2 with margins"""
from poly import *
def lv1(cap=50,A=(1.8,3.)):
    C=Cert(gens(A));L=Lin();c=cp.Variable((1,1));L.c(mul(be2,KK[1]),0);L.v(mul(be2,P(e=1,JJ=1)),0,c,0,-1)
    M=[a for a in quart if order(a)>=2];y=cp.Variable((len(M),1))
    for i,a in enumerate(M): L.v(add(flow({a:1.}),{a:-2.}),0,y,i)
    C.cons+=limcons(M,y,1)+[cp.abs(y)<=cap];C.S4(L,0,0);C.cons.append(L.close());return C,c,[([],y)] and [(M,y)]
C,c,ys=lv1();print('level1',solve(C.cons,c,cap=10));show(ys)
C,c,ys=lv1(50,(2.5,));print('level1 A=2.5',solve(C.cons,c,cap=10))
