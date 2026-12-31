"""Item 4: 10 new pairs near a double threshold. Line: t*(I + q*O), I = inner packet, O = outer packet (each normalized to its own threshold; sign in O). t_i(q) = threshold of the rays v<=v_c only (causal: exact in dn.py).
q_p: ratio at which the outer region is also critical at t=t_i. For q=q_p(1+-10^-k), k=1..7, outcomes at t=t_i(1-10^-x), x=.3...8 in steps .35. Failure of the one-change statement: collapse at some t and dispersal at a larger t<t_i.
Also q*(t)=outer threshold ratio at fixed t<t_i(q=0-type) replaced by this direct test. Usage: dbl2.py -> dbl2.csv"""
import os,sys,csv,numpy as np
from multiprocessing import get_context
sys.path.insert(0,'../scan')
import dn,ev
G=ev.G
PK=[('o1',(1,.3),(2.0,.15),1),('o2',(1,.3),(2.0,.15),-1),('o3',(1,.3),(3.0,.5),1),('o4',(1,.3),(3.0,.5),-1),('o5',(1,.3),(5.5,.2),-1),('o6',(1,.3),(6.,2.),-1),
 ('i1',(.45,.1),(1,.3),1),('i2',(.45,.1),(1,.3),-1),('i3',(.6,.15),(1,.3),-1),('i4',(.3,.08),(1,.3),1)]
def bis(f,lo,hi,tol):
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if m in(lo,hi): break
        if f(m): hi=m
        else: lo=m
    return lo
def thr(v,h,g=None,tol=1e-13):
    f=lambda t:dn.run(v,t*h)[0]!=0
    if g is None:
        a=.02
        while not f(a):a*=1.1
        lo,hi=a/1.1,a
    else:
        lo,hi=g*.98,g*1.02
        while f(lo):lo*=.95
        while not f(hi):hi*=1.05
    return bis(f,lo,hi,tol)
def job(z):
    (nm,(ci,wi),(co,wo),sg),N=z;R=max(co+3*wo,ci+5*wi);v=np.linspace(0,R,N+1);HI=G(v+1e-300,ci,wi);HO=G(v+1e-300,co,wo)
    HI=HI*thr(v,HI,tol=1e-13);HO=sg*HO*thr(v,HO,tol=1e-13)
    v1=v[dn.run(v,(1+1e-11)*HI)[1]];v2=v[dn.run(v,(1+1e-11)*HO)[1]];vc=v1+.4*(v2-v1);k=int(np.searchsorted(v,vc))
    if v2<v1+.1: return [nm,N,'no two separate critical rays',v1,v2]
    ti=lambda q:thr(v[:k],(HI+q*HO)[:k]);cl=lambda q:dn.run(v,ti(q)*(1-1e-11)*(HI+q*HO))[0]!=0
    lo,hi=.05,6.
    if cl(lo) or not cl(hi): return [nm,N,'no double threshold in q=.05..6',v1,v2,cl(lo),cl(hi)]
    qp=bis(cl,lo,hi,1e-10);X=np.arange(.3,8.01,.35);out=[];bad=0;xs=[]
    for sgn in (-1,1):
        for e in range(1,8):
            q=qp*(1+sgn*10.**-e);h=HI+q*HO;t=ti(q);o=[dn.run(v,t*(1-10**-x)*h)[0] for x in X];s=''.join('0' if a==0 else '1' for a in o);bad+='10' in s;xs.append('%+.0e:%s'%(sgn*10.**-e,s))
    return [nm,N,'q_p %.8f'%qp,'%.3f'%v1,'%.3f'%v2,'failures %d'%bad]+xs
if __name__=='__main__':
    F='dbl2.csv';done={(l[0],int(l[1])) for l in csv.reader(open(F))} if os.path.exists(F) else set()
    with get_context('fork').Pool(5) as p,open(F,'a',newline='') as fh:
        for r in p.imap_unordered(job,[(a,N) for N in (800,1600) for a in PK if (a[0],N) not in done]): csv.writer(fh).writerow(r);fh.flush();print(*r,flush=True)
