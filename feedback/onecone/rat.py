"""Y=(1+r)^{-1} sum_l r^(l+1) y_l, l=0..2. Condition times (1+r)^2:
 sum r^l (ydot_l-(l+1)y_l) + r^(l+1)(ydot_l - l y_l) + (1+r)^2 be2 [KK(r)-c kappa] + (1+r)^2 be2 sum r^(l+1) y_l >= 0,
 with sum r^l y_l >= -kappa sum r^l tau_l and kappa<=k0. Slack: + s*sum_l r^l*|deg2 monomials|^2 in the quartic condition."""
import sys,time,pickle
from poly2 import *
D2=[(a,) for a in ('gg','gJ','gb','JJ','Jb','bb','e','n','t','m','q','R','w')]
def interior(): return add(*[mul({mono(a[0]):1.},{mono(a[0]):1.}) for a in D2])
def build(k0,c=None,s=None,ltau=2,mults=1,gensA=(1.8,3.),nl=3):
    C=Cert(gens(gensA));L=Lin();c_=cp.Variable((1,1));s_=cp.Variable((1,1),nonneg=True);pw=[1,2,1]
    if c is not None: C.cons.append(c_==c)
    if s is not None: C.cons.append(s_==s)
    I=interior()
    for l in range(5): L.v(I,l,s_,0)
    for i,x in enumerate(pw):
        for l in range(3): L.c(mul(be2,KK[l]),l+i,x)
        L.v(mul(be2,kap),i,c_,0,-x)
    for M2 in (be2,P(gg=1),P(JJ=1),P(bb=1))[:mults]:
        for sh in range(3):
            for p,l,v,i in future(C): L.v(mul(M2,p),l+sh,v,i,-1.)
    LL=Lin();ys=[]
    for l in range(nl):
        M=[a for a in quart if order(a)>=l];y=cp.Variable((len(M),1));ys.append((M,y))
        C.cons+=limcons(M,y,l-1)
        for i,a in enumerate(M):
            f=flow({a:1.});L.v(add(f,{a:-(l+1.)}),l,y,i);f2=add(f,{a:-float(l)})
            if f2: L.v(f2,l+1,y,i)
            LL.v({a:1.},l,y,i)
    if k0 is not None:
        for l in range(nl): LL.v(I,l,s_,0)
        for l in range(ltau):
            for p,v,i in C.S2('tau%d '%l):
                LL.v(mul(kap,p),l,v,i)
                for ii,x in enumerate(pw): L.v(mul(be2,p),l+1+ii,v,i,-x*k0)
        C.S4(LL,0,nl-1);C.cons.append(LL.close())
    C.S4(L,0,4);C.cons.append(L.close());return C,c_,s_,ys
def traces(C,ys):
    T=[cp.trace(X) if X.shape[0]>1 else X[0,0] for tag,lv,X in C.log if tag!='future']
    F=[cp.norm1(v)+cp.norm1(W) for tag,lv,X in C.log if tag=='future' for v,W in [X]]
    return cp.sum(cp.hstack(T))+sum(F)+sum(cp.norm1(y) for M,y in ys)
def run(k0,c,mu=1e-4,tl=500,**kw):
    C,c_,s_,ys=build(k0,c,None,**kw);tr=traces(C,ys);pr=cp.Problem(cp.Minimize(s_[0,0]+mu*tr),C.cons)
    try: pr.solve(solver=cp.CLARABEL,max_iter=100,time_limit=tl)
    except Exception as ex: print('solver:',str(ex)[:80])
    return pr.status,c_.value,s_.value,C,ys,tr.value
if __name__=='__main__':
    k=None if sys.argv[1]=='q' else float(sys.argv[1]);c=float(sys.argv[2]);mu=float(sys.argv[3]);t0=time.time();st,cv,sv,C,ys,tr=run(k,c,mu)
    print('k0',k,'c',c,'mu',mu,st,'slack',None if sv is None else float(sv[0,0]),'trace',tr,'%.0fs'%(time.time()-t0),flush=True);show(ys,5e-2)
