"""Leading mode u(t)=e^{lt}*periodic. Label rule: outgoing cones labelled so that b(x_g(t))=0. Gives c(t) (periodic solution of c'=(1-a_C)c-int_{x_g}^1 (1+a)(m[u]-c m[V])dy/y, unique because V grows slower) and tests m[u-cV]>0 on (0,1].
Rules: g*rho_c, or the zero of theta ('f': x_f while it is in (0,1), otherwise g*rho_c)."""
from state import *
def path(nm):
    f=D+'/data/path_%s.npz'%nm; c=get(nm)
    if not os.path.exists(f):
        i=c.ph(.6); w,V=np.linalg.eig(c.map(i)); u=V[:,w.real.argmax()].real; U=[u]
        for j in range(i,i+c.n): u=c.step(j%c.n)@u; U.append(u)
        np.savez(f,i=i,U=np.array(U))
    z=np.load(f); c.map(int(z['i'])); return c,int(z['i']),z['U']
if __name__=='__main__':
    for nm in sys.argv[1].split(','):
        c,i,U=path(nm); s=c.s; n=c.n; dt=c.H/n; lam=np.log(abs(c.w[0]))/c.H; xs=np.geomspace(.04*c.rc.min(),1,700); l=np.log(xs); ev=s.o.ev(xs); K=[(i+j)%n for j in range(n+1)]; mu=[]; mv=[]; al=[]
        for j,k in enumerate(K): R=ev@c.Rm(k); mu.append(R@U[j]*np.exp(-lam*j*dt)); v=c.shift(k); mv.append(R@v); al.append(ev@(s.G[k]/s.B[k]))
        mu,mv,al=map(np.array,(mu,mv,al)); sg=np.sign(mu[:,-1:]); mu*=sg; mv*=sg; mv*=1.                       # sign of the mass at C; c is for V times this sign
        th=np.array([ev@s.th[k] for k in K]); xf=np.array([ (lambda z: xs[z[-1]] if len(z) else np.nan)(np.where(t[1:]*t[:-1]<0)[0]) for t in th]); rc=c.rc[K]
        for rule in ('0.05','0.5','1','1.5','2','3','4','6','f1','f2','f4'):
            g=float(rule.strip('f')); xg=np.minimum(g*rc,1.); xg=np.where(np.isnan(xf),xg,np.minimum(1,np.maximum(xf,xg))) if rule[0]=='f' else xg
            q=lambda j,F: (lambda C:C[-1]-np.interp(np.log(xg[j]),l,C))(np.r_[0,np.cumsum(.5*(F[1:]+F[:-1])*np.diff(l))]); P=np.array([1-s.a[k]-lam+q(j,al[j]*mv[j]) for j,k in enumerate(K)]); Qs=np.array([q(j,al[j]*mu[j]) for j in range(n+1)]); cc=0.
            for rep in range(12):
                C=[cc]
                for j in range(n): a,b=P[j],P[j+1]; cc=((1+a*dt/2)*cc-dt/2*(Qs[j]+Qs[j+1]))/(1-b*dt/2); C.append(cc)
            C=np.array(C); M=mu-C[:,None]*mv; r=(M/abs(M).max(1)[:,None]); bad=(M<=0); t=.6+dt*np.arange(n+1); tb=np.where(bad.any(1))[0]; o=xs>=0
            print(nm,'rule',rule,'| m>0 everywhere at all times' if not len(tb) else '| m<=0 at %d %% of the times, t %.2f..%.2f, largest x/rho_c with m<=0: %.2f, largest x %.3f'%(100*len(tb)/(n+1),t[tb[0]],t[tb[-1]],max((xs[bad[j]].max()/rc[j]) for j in tb),max(xs[bad[j]].max() for j in tb)),'| c(end)/c(0) %.3f'%(C[-1]/C[0]),flush=True)
