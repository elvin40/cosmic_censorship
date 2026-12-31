"""Columnwise approximate inverse: for a unit vector e iterate x += V0 r, r=e-Ux, V0 = (inverse of U on a core box) + identity outside. Prints |r|/|e| in the weighted norm after 0,1,2,... steps; a value <1 for EVERY e proves invertibility (here: sample columns, floating point, NOT rigorous).
args: sol MC NC k1 k2 g(tuple) steps "((m,n),...)" padm padn"""
import sys,time
from rt import *
from spec import load
from inv import build
import scipy.linalg as sl
a=sys.argv; mu,C=load(a[1]); MC,NC=int(a[2]),int(a[3]); k1,k2=float(a[4]),float(a[5]); g=np.array(eval(a[6]),float); g/=g[0]; st=int(a[7]); pts=eval(a[8]); pm,pn=int(a[9]),int(a[10])
c=RT(MC,NC); t=time.time(); U,ig=build(c,mu,c.proj(pad(C,MC,NC))); lu=sl.lu_factor(U,overwrite_a=True); print(a[1],'core',MC,NC,'size',c.size,'k',k1,k2,'%.0f s'%(time.time()-t),flush=True)
for m0,n0 in pts:
    M,N=max(m0,MC)+pm,max(n0,NC)+pn; s=RT(M,N); D=pad(C,M,N); f=s.grid(D); da=s.Oinv(mu,s.DO(D)+s.G1(D)); lw=np.log(np.where(s.m==0,1,2)*np.where(s.n==0,1,2))+s.m*np.log(k1)+s.n*np.log(k2); W=lambda X,d:(g[:,None,None]*cab(X)*np.exp(lw-lw[m0+((m0%2==0)==(d==3)),n0])).sum()/g[d]
    for d in range(4):
        m,n=m0+((m0%2==0)==(d==3)),n0
        if d==0 and n%2==0: continue
        e=np.zeros((4,M,N),complex); e[d,m,n]=1; r=e.copy(); o=[]
        for q in range(st):
            y=c.pack(r[:,:MC,:NC]); z=sl.lu_solve(lu,y); l=z[ig]; z[ig]=0; X=r.copy(); X[:,:MC,:NC]=c.unpack(z); r=r-(X+s.Oinv(mu,s.A(mu,f,X))+l*da); o.append(W(r,d))
        print('  e: field %d m %d n %d'%(d+1,m,n),' '.join('%.3g'%v for v in o),flush=True)
