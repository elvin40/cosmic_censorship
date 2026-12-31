"""Cone test modulo the shift mode V=h_t+x h_x (rate 1-kappa). N is replaced by Nhat = N[psi-G(psi)V], G = least-squares coefficient of N[psi] on N[V] for x<x0 with weight (x0/x)^2 dlog x (values N x0/x). Same linear programs as cone.py.
usage: quot.py mode|image states deltas kaps [m1:M1:al:be] [p]"""
from cone import *
class QN(CN):
    def __init__(c,nm,deltas,**k):
        super().__init__(nm,deltas,**k); s,h,H=load(D0+'/st/'+nm); c.V={}
        for d,t in c.t0.items(): u=s.at(h,t); r=s.o.rhs(u)[0]; dx=np.where((s.o.fields(u)[2]-s.x)[0]>=0,u@s.o.D.T,u@s.o.DL.T)[0]; c.V[d]=r+s.x*dx
        c.N0={d:c.f[d]['N'].copy() for d in deltas}; c.po0=c.po.copy()
    def setx(c,d,x0):
        V=c.V[d]; g=np.geomspace(.005*x0,x0,200); W=c.s.o.ev(g)@c.N0[d]*(x0/g)[:,None]; v=W@V; G=v@W/(v@v); c.f[d]['N']=c.N0[d]-np.outer(c.N0[d]@V,G); c.po=c.po0-np.outer(V,G@c.po0); return abs(c.f[d]['N']@(c.S[d]@V)).max()/abs(c.N0[d]@V).max()
if __name__=='__main__':
    a=sys.argv; ds=[float(v) for v in a[3].split(',')]; ks=[float(v) for v in a[4].split(',')]; K=tuple(float(v) for v in a[5].split(':')) if len(a)>5 else None; p=float(a[6]) if len(a)>6 else 1.; os.makedirs(D0+'/res',exist_ok=True)
    for nm in a[2].split(','):
        c=QN(nm,ds); print('case',nm,'H %.5f'%c.H,'rates',fmt(c.w[:3],c.H),flush=True)
        for d in ds:
            for kap in ks:
                x0=kap*c.rc(c.t0[d]); er=c.setx(d,x0)
                try: b=c.mode(d,x0,p)
                except IndexError: continue
                print('  delta %.2f kap %.2f x0 %.6f (|Nhat S V|/|N V| %.0e) | mode: min %.3f max %.3f lower core %.3f (x/x0 %.3f) upper core %.3f (%.3f)'%(d,kap,x0,er,*b[:3],b[4]/x0,b[3],b[5]/x0),flush=True)
                if a[1]=='image':
                    f=D0+'/res/Q%s_%g_%g_%s_%g.json'%(nm,d,kap,a[5].replace(':','_'),p)
                    if os.path.exists(f): r=json.load(open(f))
                    else: r=c.image(d,x0,K,p); json.dump(r,open(f,'w'))
                    print('    cone',K,'INVARIANT' if r['ok'] else 'not invariant','gain %.4f rate>=%s'%(r['gain'],'%.3f'%r['rate'] if r['rate'] else '-'),'image: min %.3f max %.3f lower %.3f upper %.3f at x/x0'%tuple(r['R']) if 'R' in r else r['why'],np.round(np.array(r.get('at',[]))/x0,3),'unsolved',r['bad'],flush=True)
