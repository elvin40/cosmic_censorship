"""(a) K=1/3: signs of J1,J2,J3, cooperativity, images; (b) gain of the explicit test function N0=x^2/(x^2+rc^2): largest g with (sg S)psi1-g psi1 in K, psi1=(sg S)psi0 or psi0; (c) region inside an ingoing ray: smallest x_b(t)/x_max(t)."""
from halfmap import *; from coop2 import xmax
lam=step(-1.,1.5,12.)
def member(c,i,psi,M,kx):
    s=c.s; S,N,m=ops(c,i,lam); ix=c.ix; x=s.x[ix]; u=x>=kx*c.rc[i]; F=np.vstack([S[ix]/x[:,None],(M*m-N)[ix][u]]); F/=abs(F).max(1)[:,None]; far=np.r_[x>=.3*c.rc[i],np.ones(u.sum(),bool)]; F=F[far]; v=F@shift(s,i); t=F@psi; v/=abs(v).max(); p=v>1e-4; q=v<-1e-4; z=~p&~q
    return (t[z]>=0).all() and max(t[q]/v[q],default=-np.inf)<=min(t[p]/v[p],default=np.inf)
for key in ('2','3','4','5'):
    c=CN(key); s=c.s
    for d in (.6,.7):
        i=c.ph(d); S,N,m=ops(c,i,lam); Q=c.map(i); X=s.x/c.rc[i]; psi=np.linalg.pinv(np.vstack([N,s.mean]),rcond=1e-10)[:,:s.nx]@(X**2/(1+X**2)); out=[]
        for j in range(3):
            inK=member(c,i,psi,1.35,2.1); im=Q@psi; g=[r for r in np.arange(0,3.2,.02) if member(c,i,im-np.exp(c.H*(r))/abs(c.w[0])*psi,1.35,2.1)]; out.append('step %d in K %s, max rate %s'%(j,inK,'%.2f'%max(g) if g else 'none')); psi=im/abs(im).max()
        print('test function sol',key,'d',d,'|',' ; '.join(out),flush=True)
        if d==.7:
            res=[];n=s.m; st=max(1,n//(4*int(c.H))); T=list(range(i,i+n,st)); xm=[]
            for t in T:
                x,K,q=coop(c,t%n,lam,160); k=xmax(x,K,q,lam); xm.append(x[k-1])
            xm=np.array(xm)
            for tb in range(4,len(T),2):            # ray that ends at x_max(tb); go back in time: dx/dt=x-B
                xb=xm[tb]; ok=True; tt=T[tb]
                for w in range(T[tb]-1,i-1,-1): B=float((s.o.ev(np.array([xb]))@s.B[w%n])[0]); xb-=(xb-B)*s.H/n; xb=min(xb,1.); ok&= (w-i)%st>0 or xb<=xm[(w-i)//st]*1.0001
                res.append(((T[tb]-i)*s.H/n,xm[tb],ok,xb))
            good=[r for r in res if r[2]]; print('   cooperative inside a ray from d=.7 for a time',' '.join('%.2f(end x %.3f, start x %.3f)'%(r[0],r[1],r[3]) for r in good[-3:]),flush=True)
CASES['K13']='K13 80 8 10 .05'; c=CN('K13'); s=c.s; c.rc=np.full(len(c.rc),c.rc[0]); print('K13 rc',c.rc[0],'multipliers',np.log(abs(c.w[:5]))/c.H)
f=fields(c,0,n=300); x,th,a,B,sg,tp,Ch=f; J1=(1+a)*th**2-a; J2=2*sg-3*th+th**3; print(' min J1/th^2 %.3f, J2/th %.3f, Ch/th %.3f'%((J1/th**2).min(),(J2/th).min(),(Ch/th).min()),'max x with all >=0:',x[np.where((J1<0)|(J2<0)|(Ch<0))[0][:1]])
x,K,q=coop(c,0,lam,200); k=xmax(x,K,q,lam); print(' cooperative up to x=%.3f'%x[k-1]); np.set_printoptions(precision=3,suppress=True); print(' a(1),th(1)',a[-1],th[-1])
