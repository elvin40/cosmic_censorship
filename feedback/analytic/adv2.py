"""Longer runs of adv.py: 2500 evaluations, four seeds of the bases 1 and 3 and two new bases (narrow pulses near the center; powers |v-c|^1.1 sign changes), then n up to 24."""
import adv,ser,numpy as np,sys
from multiprocessing import get_context
R=3.;o=adv.B
def B(k,v):
    if k==4: return [np.exp(-((v-c)/.04)**2) for c in np.linspace(.2,2.8,14)]
    if k==5: return [np.abs(v-c)**1.1 for c in np.linspace(.1,2.9,14)]
    return o(k,v)
adv.B=B
def job(a):
    k,s,E=a;g=np.random.default_rng(1000+100*k+s);x=g.normal(size=14);f=adv.val(k,x,101);st=.5
    for e in range(E):
        y=x+st*g.normal(size=14)*(g.random(14)<.4);w=adv.val(k,y,101)
        if w<f: x,f=y,w;st=min(st*1.3,1)
        else: st=max(st*.97,.005)
    r=[]
    for N in (101,201,401):
        q=adv.val(k,x,N,True);r.append('N %d W %.4f (n %d v %.2f) K %.4f'%(N,q[0],q[2],q[1],q[3]))
    v=np.linspace(0,R,201);h=np.tensordot(x,np.array(B(k,v)),1);C,_=ser.run(v,ser.zero(v,h/np.abs(h).max(),25),True,200);W=-ser.expm(C);j=v>.1*R;q=(W[j][:,1:]/C[j][:,1:2]**np.arange(1,25)).min(0)
    return 'basis %d seed %d | '%(k,s)+' | '.join(r)+' | min over rays, n=2..24: '+' '.join('%.3g'%z for z in q[1:])
if __name__=='__main__':
    with get_context('fork').Pool(5) as P:
        for r in P.imap(job,[(k,s,2500) for s in range(3) for k in (1,3,4,5)]): print(r,flush=True)
