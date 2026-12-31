"""Exploratory: are these functions of s monotone on the dispersing part of each line?
G(s)=sup_u gbar on the outer ray (finite exactly for dispersal); U(v;s)=proper time at the center when the ray v arrives (tested on every ray); maxmu(s). Lines L1-L14 (1200 rays) and random lines of adv.py (600 rays)."""
import re,sys,numba as nb,numpy as np,ev
from adv import M,r as RA,S as SA
import lines
src=open('ev.py').read();src=src[src.index("@nb.njit(cache=True,error_model='numpy')\ndef run("):src.index('def grid(')]
src=src.replace('cache=True,','').replace('def run(','def run2(').replace("pk=0.;","pk=0.;Gm=0.;UA=np.zeros(N);").replace("        if u9<0 and mm>.9: u9=u\n","        if u9<0 and mm>.9: u9=u\n        Gm=max(Gm,gb[n-1])\n").replace("        n-=s\n","        if s: UA[N-n]=u+du*r[0]/(r[0]-r2[0])\n        n-=s\n")
src=re.sub(r"return (\d),.*?(?=\n)",r"return \1,Gm,pk,UA,N-n",src)
ns=dict(np=np,nb=nb,geom=ev.geom);exec(src,ns);run2=ns['run2']
D=np.r_[np.arange(.05,.9,.05),1-10**-np.arange(1.,4.1,.25)]
def test(r,v,s0):
    q=[run2(r,s0*x*v) for x in D];q=[a for a in q if a[0]==0];x=D[:len(q)];G=np.array([a[1] for a in q]);P=np.array([a[2] for a in q]);k=min(a[4] for a in q);U=np.array([a[3][:k] for a in q])
    f=lambda y:float((np.diff(y)/abs(y[:-1])).min());dU=np.diff(U,axis=0)/U[:-1]
    return f(G),f(P),float(dU[:,3:].max()),G[-1]
if __name__=='__main__':
    print('line, smallest relative step of G(s), of max mu(s) (negative = not monotone), largest relative step of U (positive = not decreasing), G near threshold')
    import json;C=json.load(open('changes.json'))
    for l,(R,f) in lines.L.items(): r=ev.grid(R,1200);print(l,'%.2e %.2e %.2e %.3g'%test(r,f(r),C[l]['changes'][0][1]*.9999),flush=True)
    Z=[]
    for sd in range(int(sys.argv[1])):
        a=np.random.default_rng(sd).normal(size=8);a/=np.linalg.norm(a);Z.append(test(RA,a@M,SA(a)))
    Z=np.array(Z);print('random lines',len(Z),'G not monotone',(Z[:,0]<-1e-6).sum(),'min',Z[:,0].min(),'| max mu not monotone',(Z[:,1]<-1e-6).sum(),Z[:,1].min(),'| U not decreasing',(Z[:,2]>1e-6).sum(),Z[:,2].max())
