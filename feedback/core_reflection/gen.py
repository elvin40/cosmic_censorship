"""Images of the generators of the cone {x^kap N nondecreasing, N>=0 on (0,1)} modulo the shift: psi_y with N=1_{x>y} x^{-kap}. For each y: is there c with N1-c*Ns >=0 (and x^kap N1 - c.. nondecreasing) on (0,1)?
Prints the interval of y for which the image is in the cone and the sign of q. kap=inf: N>=0 with generators = narrow bumps."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from label import *
def feas(A,v):                      # exists c: A-c v>=0 (tolerance relative)
    tol=1e-6*abs(A).max(); lo,hi=-np.inf,np.inf; vm=abs(v).max(); p=v>1e-9*vm; n=v<-1e-9*vm
    if p.any(): hi=((A[p]+tol)/v[p]).min()
    if n.any(): lo=((A[n]+tol)/v[n]).max()
    z=~p&~n; return (lo<=hi) and (A[z]>=-tol).all(), hi-lo
if __name__=='__main__':
    for key in sys.argv[1].split(','):
        c=CN(key); s=c.s
        for d in [float(q) for q in sys.argv[2].split(',')]:
            i=c.ph(d); c.setN(i); Q=c.map(i); v=c.Nop@shift(s,i); xs=np.geomspace(c.X[2],1,300); ev=s.o.ev(xs); vv=ev@v
            po=np.linalg.pinv(np.vstack([c.Nop[c.ix],s.mean]),rcond=1e-10)[:,:-1]
            for kap in sys.argv[3].split(','):
                ys=np.geomspace(c.X[2],.97,28); ok=[];qq=[];mn=[]
                for y in ys:
                    X=c.X
                    if kap=='inf': N0=np.exp(-.5*(np.log(X/y)/.12)**2)
                    else: N0=.5*(1+np.tanh(np.log(X/y)/.1))*X**(-float(kap))
                    N0=N0*X**2/(X**2+1e-4*y**2); N1=ev@(c.Nop@(Q@(po@N0))); f,_=feas(N1,vv); 
                    ok.append(f); qq.append((s.mean@c.Nop@(Q@(po@N0)))/(np.gradient(X)@N0)); 
                print('sol %s d %.1f kap %s x0 %.3f | N1>=0 mod shift:'%(key,d,kap,1.7*c.rc[i]),''.join('+' if o else '.' for o in ok),'| q sign',''.join('+' if q>0 else '-' for q in qq),flush=True)
