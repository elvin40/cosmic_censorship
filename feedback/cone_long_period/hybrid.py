"""Mixed cone: for x>=x0  m1 JN<=N<=M1 JN with N at the fixed label of C; for x<x0  al (x/x0)e<=Nhat<=be (x/x0)e, Nhat=N[psi-G(psi)V] (quot.py), e=JN(x0). usage: hybrid.py mode|image states deltas kaps [m1:M1:al:be]"""
from quot import *
class HN(QN):
    def setx(c,d,x0):
        V=c.V[d]; g=np.geomspace(.005*x0,x0,200); W=c.s.o.ev(g)@c.N0[d]*(x0/g)[:,None]; v=W@V; G=v@W/(v@v); c.Nh=c.N0[d]-np.outer(c.N0[d]@V,G); c.f[d]['N']=c.N0[d]; return abs(c.Nh@(c.S[d]@V)).max()/abs(c.N0[d]@V).max()
    def hmode(c,d,x0):
        w,V=np.linalg.eig(c.S[d]); q=V[:,w.real.argmax()].real; r=c.N0[d]@q; s=np.sign(c.mean@r); r=s*r; u=s*(c.Nh@q); e=(c.s.o.ev(np.array([x0]))@c.J@r)[0]; o=c.xs>=x0; a,b=c.ev@r,c.ev@c.J@r; k=(c.ev@u)[~o]/e/(c.xs[~o]/x0); return (a/b)[o].min(),(a/b)[o].max(),k.min(),k.max()
    def image(c,d,x0,K,step=1):
        m,M,al,be=K; X=c.X; ix=c.ix; Q=c.S[d]; wc=(X[X<x0]/x0)[:,None]; P=c.po[:,ix]*X; T=c.N0[d]; f=T@P; fh=(c.Nh@P)[ix]; j=c.J@f; e0=c.s.o.ev(np.array([x0]))[0]; e=e0@j; t=f[ix]; jj=j[ix]; o=X>=x0
        A=np.vstack([(t[o]-m*jj[o])/X[o][:,None],(M*jj[o]-t[o])/X[o][:,None],be*wc*e-fh[~o],fh[~o]-al*wc*e]); A/=abs(A).max(1)[:,None]; one=c.mean@f; bad=[0]
        def lp(g,nr):
            a=abs(g).max(); r=linprog(g/a,A_ub=-A,b_ub=np.zeros(len(A)),A_eq=nr[None],b_eq=[1.],bounds=(-1e6,1e6),method='highs')
            if r.status not in (0,3): bad[0]+=1
            return r.fun*a if r.status==0 else -np.inf if r.status==3 else np.nan
        T2=T@Q@P; J2=c.J@T2; T2x,J2x=c.ev@T2,c.ev@J2; H2x=c.ev@(c.Nh@Q@P); e2=e0@J2; g=lp(c.mean@T2,one); out=dict(gain=g,rate=(np.log(abs(c.w[0]))+np.log(g))/c.H if g>0 else None); xs=c.xs; oo=xs>=x0; I0=np.where(oo)[0]; I1=np.where(~oo)[0]
        if not lp(e2,one)>0 or min(lp(J2x[a],one) for a in I0[::6])<=0: return dict(out,ok=False,why='image has JN<=0',bad=bad[0])
        O=np.array([(lp(T2x[a],J2x[a]),-lp(-T2x[a],J2x[a])) for a in I0]); I=np.array([(lp(H2x[a],e2),-lp(-H2x[a],e2)) for a in I1])/(xs[~oo]/x0)[:,None]; R=[O[:,0].min(),O[:,1].max(),I[:,0].min(),I[:,1].max()]; at=[xs[oo][O[:,0].argmin()],xs[oo][O[:,1].argmax()],xs[~oo][I[:,0].argmin()],xs[~oo][I[:,1].argmax()]]
        return dict(out,ok=bool(R[0]>m and R[1]<M and R[2]>al and R[3]<be and g>0),R=[float(v) for v in R],at=[float(v) for v in at],bad=bad[0])
if __name__=='__main__':
    a=sys.argv; ds=[float(v) for v in a[3].split(',')]; ks=[float(v) for v in a[4].split(',')]; K=tuple(float(v) for v in a[5].split(':')) if len(a)>5 else None; os.makedirs(D0+'/res',exist_ok=True)
    for nm in a[2].split(','):
        c=HN(nm,ds); print('case',nm,'H %.5f'%c.H,'rates',fmt(c.w[:3],c.H),flush=True)
        for d in ds:
            for kap in ks:
                x0=kap*c.rc(c.t0[d]); er=c.setx(d,x0)
                if x0>.95: continue
                print('  delta %.2f kap %.2f x0 %.6f (|Nhat S V|/|N V| %.0e) | mode: outer min %.3f max %.3f, core modulo shift lower %.3f upper %.3f'%(d,kap,x0,er,*c.hmode(d,x0)),flush=True)
                if a[1]=='image':
                    f=D0+'/res/H%s_%g_%g_%s.json'%(nm,d,kap,a[5].replace(':','_'))
                    if os.path.exists(f): r=json.load(open(f))
                    else: r=c.image(d,x0,K); json.dump(r,open(f,'w'))
                    print('    mixed cone',K,'INVARIANT' if r['ok'] else 'not invariant','gain %.4f rate>=%s'%(r['gain'],'%.3f'%r['rate'] if r['rate'] else '-'),'image: min %.3f max %.3f lower %.3f upper %.3f at x/x0'%tuple(r['R']) if 'R' in r else r['why'],np.round(np.array(r.get('at',[]))/x0,3),'unsolved',r['bad'],flush=True)
