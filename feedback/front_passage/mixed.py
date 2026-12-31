"""Majorant multiplier r when the time interval [ta,tb] (front in the core) is treated by |Phi(tb,ta)|, Phi the propagator of the exact equation D dv = A dv, and the rest of the half period by the pointwise majorant. usage: name g ta_list tb_list"""
from ptw import *
def stepmat(o,j,maj):
    x,l,dt=o.y,o.ly,o.dt; n=len(x); A=o.Ac[j].astype(float); B=o.bg[j][3]; dg=np.diag(np.diag(A)); M=np.eye(n)+dt*((abs(A-dg)+dg) if maj else A); xb=np.log(np.minimum(x+(B-x)*dt,1.)); r=np.clip(np.searchsorted(l,xb)-1,0,n-2); f=np.clip((xb-l[r])/(l[r+1]-l[r]),0,1)[:,None]; return (1-f)*M[r]+f*M[r+1]
def prop(o,a,b,maj):
    Q=np.eye(len(o.y))
    for j in range(a,b): Q=stepmat(o,j%o.n,maj)@Q
    return Q
rad=lambda M:abs(np.linalg.eigvals(M)).max()
def prep(nm,g,**k):
    o=P(nm,g,**k); o.Ac=[o.gen(j)[0].astype(np.float32) for j in range(o.n)]; return o
if __name__=='__main__':
    nm=sys.argv[1]
    for g in (float(v) for v in sys.argv[2].split(',')):
        o=prep(nm,g); W=int(round(.1/o.dt)); nb=int(np.ceil(o.n/W)); e=np.linspace(0,o.n,nb+1).round().astype(int); M=[prop(o,a,b,True) for a,b in zip(e,e[1:])]; X=[prop(o,a,b,False) for a,b in zip(e,e[1:])]; tm=.6+o.dt*e
        def r(p,q):                                   # blocks p..q-1 exact
            Q=np.eye(len(o.y)); E=np.eye(len(o.y))
            for b in range(p,q): E=X[b]@E
            for b in range(nb): Q=(M[b] if not p<=b<q else abs(E) if b==p else np.eye(len(o.y)))@Q
            return rad(Q)
        tot=np.eye(len(o.y)); [tot:=x@tot for x in X]; print(nm,'g %.1f positive m %s | exact multiplier %.2e | full exact |Phi| %.2e'%(g,o.pos,rad(tot),rad(abs(tot))),flush=True)
        tf=tm[-1]; 
        for q in range(nb-9 if nm[0]=='s' else nb-9,nb+1):
            best=None
            for p in range(q-1,-1,-1):
                v=r(p,q)
                if v<.5: best=(p,v); break
            if best: print('   exact on [%.2f, %.2f] (length %.2f of H %.2f; zero of theta from %.2f rho_c): r = %.3f | half length: r = %.1e'%(tm[best[0]],tm[q],tm[q]-tm[best[0]],o.c.H,o.xf[e[best[0]]]/o.rc[e[best[0]]],best[1],r((best[0]+q)//2,q)),flush=True)
