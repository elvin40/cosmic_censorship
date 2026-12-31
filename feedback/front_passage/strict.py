"""Strict version of (H2): for x<y the condition beta(y) S_b(x)>=0 is an exact sign condition (beta=0 for y>=y0, y0 = first zero of S_b; beta>=0 for y<y0). For y<x the margin is measured against the plateau kernel 3y/x:
eps = min_{y<x<=X1} (K(x,y)+beta(y) S_b(x))/(3 y/x), beta(y)>=0 chosen for each y. Prints eps for the largest X1 with eps>0, .1, .3 and for the X1 of CORE_REFLECTION; two grids."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../core_reflection']; from state import get; from coop import coop,step
import numpy as np
def eps(c,i,L,n,X1s,skip=.02):
    x,K,q=coop(c,i,step(*L),n); l=np.log(x); M=K/np.gradient(l)[None,:]; Sb=2*q['th']*q['Ch']+step(*L)(q['X'])[0]*q['C']; z=np.where(Sb<=0)[0]; z=[a for a in z if x[a]>.1*c.rc[i]]; y0=z[0] if z else n; out=[]
    kx=[int(np.searchsorted(x,v,side='right')) for v in X1s]; res=np.full((n,len(kx)),np.inf); arg=np.full((n,len(kx)),0.)
    for y in range(2,n):
        o=np.where(l>l[y]+skip)[0]; r=M[o,y]/(3*x[y]/x[o]); s=Sb[o]/(3*x[y]/x[o])
        for a,k in enumerate(kx):
            u=o<k
            if not u.any(): continue
            f=lambda b:(r[u]+b*s[u]).min()
            if y<y0:                                   # concave in beta>=0: ternary search
                lo,hi=0.,1.
                while f(hi)>f(.6*hi) and hi<1e6: hi*=2
                for _ in range(50):
                    p,q_=lo+(hi-lo)/3,hi-(hi-lo)/3
                    if f(p)<f(q_): lo=p
                    else: hi=q_
                b=max((0.,lo),key=f)
            else: b=0.
            res[y,a]=f(b); arg[y,a]=x[o[u]][(r[u]+b*s[u]).argmin()]
    j=res.argmin(0); return [(res[j[a],a],x[j[a]]/c.rc[i],arg[j[a],a]/c.rc[i]) for a in range(len(kx))],x[y0]/c.rc[i] if y0<n else np.inf
if __name__=='__main__':
    X1s=[.2,.35,.5,.65,.8,.9,1.]
    for nm in sys.argv[1].split(','):
        c=get(nm)
        for d in (.65,1.,1.5):
            i=c.ph(d)
            for L in ((0,1,0.),(-.7,.3,4.),(-1,1.5,12.),(-.7,.3,2.)):
                o=[]
                for n in (160,280):
                    r,y0=eps(c,i,L,n,X1s); o.append('n %d '%n+' '.join('%+.2f'%v[0] for v in r))
                print(nm,'d %.2f lam %s y0/rc %.2f | eps for X1=%s: '%(d,L,y0,X1s),' | '.join(o),'| place (y,x)/rc at X1=.5: %.2f %.2f'%r[2][1:],flush=True)
