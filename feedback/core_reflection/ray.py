"""(H1),(H2) with lam_A=4 smoothstep(log X;-.7,.3) inside an ingoing ray from phase .65: longest time; constant C in N>=-C(x/x0)m(x0), x0=1.7 rc; pointwise conditions (2.3): largest X with J1,J2,Ch>=0; shift: m of the shift in the core."""
from coop2 import *
lam=step(-.7,.3,4.); CASES['32']='D2_34_113 200 12 10 .03'; CASES['51']='s51_81 300 12 10 .04'; CASES['61']='s61_97 300 12 10 .04'
key=sys.argv[1]; c=CN(key); s=c.s; n=s.m; i=c.ph(.65); st=max(1,int(n/(5*c.H))); T=list(range(i,i+n,st)); xm=[]
f=fields(c,i,xm=1.7*c.rc[i]); x,th,a,B,sg,tp,Ch=f; x0=x[-1]; C=(a*x0**2*B[-1]/(x**2*B)).max(); g=fields(c,i); ok=((1+g[2])*g[1]**2>=g[2])&(2*g[4]-3*g[1]+g[1]**3>=0)&(g[6]>=0); X1=g[0][np.where(~ok)[0][0]]/c.rc[i] if (~ok).any() else np.inf
for t in T: x,K,q=coop(c,t%n,lam,200); xm.append(x[xmax(x,K,q,lam)-1])
best=None
for tb in range(2,len(T)):
    xb=xm[tb]; good=True
    for w in range(T[tb]-1,i-1,-1):
        xb=min(1.,xb-(xb-float((s.o.ev(np.array([xb]))@s.B[w%n])[0]))*s.H/n)
        if (w-i)%st==0: good&= xb<=xm[(w-i)//st]*1.0001
    if good: best=((T[tb]-i)*s.H/n,xm[tb],xb)
if best is None: print('sol',key,'no ray found from phase .65'); sys.exit()
print('sol',key,'H %.2f rc %.4f | pointwise (J1,J2,Ch>=0) up to X=%.2f | C=%.2f | (H1),(H2) inside a ray: time %.2f, x_b from %.3f to %.3f (X %.2f)'%(c.H,c.rc[i],X1,C,best[0],best[2],best[1],best[1]/c.rc[(i+int(round(best[0]/s.H*n)))%n]),flush=True)
