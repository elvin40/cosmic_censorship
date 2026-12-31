"""For the leading mode at each time: interval of c with m(mode - c V) > 0 on (0,1] (sign of the mass at C), zero of theta x_f, ratios N/m and tau/m in the middle of the interval; the value of c that makes tau=0 at x_f."""
from state import *
def evolve(c,i,U,every):                     # columns U from step i over one half period, yields (step, U)
    for j in range(i,i+c.n):
        if (j-i)%every==0: yield j,U
        U=c.step(j%c.n)@U; U=U/abs(U).max(0)
    yield i+c.n,U
if __name__=='__main__':
    for nm in sys.argv[1].split(','):
        c=get(nm); s=c.s; i=c.ph(.6); w,V=np.linalg.eig(c.map(i)); r=V[:,w.real.argmax()].real; xs=np.geomspace(.05*c.rc.min(),1,900); ev=s.o.ev(xs); W=c.shift(i); U=np.c_[r]
        np.savez(D+'/data/mode_%s.npz'%nm,**(lambda L:dict(j=[a for a,_ in L],U=[b for _,b in L]))([(j,u.copy()) for j,u in evolve(c,i,U,max(1,c.n//50))])); z=np.load(D+'/data/mode_%s.npz'%nm)
        for j,u in zip(z['j'],z['U']):
            k=j%c.n; R=ev@c.Rm(k); m=R@u[:,0]; v=c.shift(k); mv=R@v; g=np.sign(m[-1]); m=m*g; T=ev@s.Th; t=g*(T@u[:,0]); tv=T@v; th=ev@s.th[k]; p=mv>0; hi=(m[p]/mv[p]).min() if p.any() else np.inf; q=mv<0; lo=(m[q]/mv[q]).max() if q.any() else -np.inf; zc=np.where(th[1:]*th[:-1]<0)[0]; sc=abs(mv).max()/m.max()
            cf=[t[a]/tv[a]*sc for a in zc]
            print('%s t %.2f rc %.4f a_C %.2f thC %+.2f x_f %s | m>0 for c in (%.3f, %.3f) %s | c with tau(x_f)=0: %s | m zero (c=0) at %s'%(nm,(j-i)*c.H/c.n+.6,c.rc[k],s.a[k],th[-1],np.round(xs[zc],3),lo*sc,hi*sc,'ok' if lo<hi else 'EMPTY',np.round(cf,3),np.round(xs[np.where(m[1:]*m[:-1]<0)[0]],3)),flush=True)
