# measured evaluation error against the assumed 1e-12*n0, arb at 200 bits
import sys
import os; os.environ['NH']='57'
import cert; from cert import *; import random
o=solve(.984375+cheb(Sn)[0]/64,np.arange(0,1.01,.25),Ln,NU,Nh); ctx.prec=200; w=0
for nm,odd in (('h',1),('K',0),('Q',0)):
    p=topoly(o[3][nm],odd); n0=p.n0()
    for t in range(8):
        U,x,sg=random.random()*HP,random.uniform(-1,1),random.uniform(-1,1); v=arb(0); th,ps=arb(x).acos(),arb(sg).acos(); a=[(arb(int(m))*th).cos() for m in p.ms()]; b=[(arb(int(j))*ps).cos() for j in p.js()]
        for i,k in enumerate(p.ks()):
            r=sum((int(p.re[i,m,j])*a[m]*b[j] for m in range(len(a)) for j in range(len(b))),arb(0)); q=sum((int(p.im[i,m,j])*a[m]*b[j] for m in range(len(a)) for j in range(len(b))),arb(0)); y=arb(int(k))*OMn/OMd*arb(U); v+=r*y.cos()-q*y.sin()
        w=max(w,abs(float(v/ONE-arb(float(p.ev(np.array([U]),np.array([x]),sg)[0,0]))))/n0)
print('largest evaluation error / coefficient norm: %.1e (assumed bound 1e-12)'%w)
