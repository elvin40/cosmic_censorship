"""Mode and cone test of cone_uniform/imgN.py on the states of ddsolve.py. The linear programs and the variable N are those of imgN.py (copied); new: the phase t0=argmin rho_c+delta is hit exactly (the time mesh starts there),
rho_c is integrated by a spline, and the inner weight is general.  K_N(kap;m1,M1,al,be;p) = { m1 JN<=N<=M1 JN (x>=x0); al (x/x0)^p e<=N<=be (x/x0)^p' e (x<x0) }, e=JN(x0), x0=kap*rho_c(t0).
usage: cone.py mode|image states(comma) deltas kaps [m1:M1:al:be] [p]   results of 'image' are stored in res/ and not repeated"""
from solver import *; from seed import clock; from scipy.optimize import linprog; from scipy.interpolate import make_interp_spline as mis; import json
class CN:
    def __init__(c,nm,deltas,q=5):
        s,h,H=load(D0+'/st/'+nm); z=np.load(D0+'/st/'+nm+'.npz'); c.s,c.H,c.nm=s,H,nm; c.sg0=float(z['sg']); o=s.o; nx=s.nx; g,lz,_=clock(s,h,H); r=np.exp(lz)/2; j=int(r[:-1].argmin()); n=len(g)-1
        y=[r[(j-1)%n],r[j],r[(j+1)%n]]; c.tmin=(j+.5*(y[0]-y[2])/(y[0]-2*y[1]+y[2]))/n; c.rcmin=r[j]; per=mis(g,r,k=3); c.rc=lambda t:float(per(t%1.)); c.t0={d:(c.tmin+d/H)%1. for d in deltas}
        b=np.unique(np.r_[s.sb,list(c.t0.values())]); b=b[np.r_[True,np.diff(b)>1e-9]]; b[-1]=1.; cq,a=radau(q); c.x=s.x; c.Th=np.eye(nx)-o.A; c.mean=o.A[-1]; c.J=o.A; E=[]
        for l,u in zip(b[:-1],b[1:]):
            L=o.rhs(s.at(h,l+(u-l)*cq),True)[1]; M=np.eye(q*nx)-(H*(u-l)*np.einsum('ij,jkl->ikjl',a,L)).reshape(q*nx,q*nx); E.append(np.linalg.solve(M,np.tile(np.eye(nx),(q,1)))[-nx:])
        c.S={}; c.f={}
        for d,t in c.t0.items():
            i=int(abs(b[:-1]-t).argmin()); Q=np.eye(nx)
            for k in range(len(E)): Q=E[(i+k)%len(E)]@Q
            w=np.linalg.eigvals(Q); w=w[np.argsort(-abs(w))]; c.w=w; c.S[d]=np.sign(w[0].real)*Q/abs(w[0]); hh=s.at(h,t); th,G,B=o.fields(hh); th,G,B=th[0],G[0],B[0]; Ga=o.I@((2*th*o.xi)[:,None]*c.Th); m=Ga-(o.A@(G[:,None]*Ga))/B[:,None]
            c.f[d]=dict(th=th,a=G/B-1,m=np.sign(th[-1])*m,N=np.sign(th[-1])*(2*th[:,None]*c.Th-(G/B-1)[:,None]*m),x=c.x)
        x=c.x; c.ix=ix=np.arange(1,nx); c.X=x[ix]; c.po=np.linalg.pinv(np.vstack([c.Th,c.mean[None]]))[:,:nx]; c.xs=np.sort(np.r_[c.X,.5*(c.X[1:]+c.X[:-1]),c.X[:1]/2]); c.ev=o.ev(c.xs)
    def mode(c,d,x0,p=1.):
        w,V=np.linalg.eig(c.S[d]); r=c.f[d]['N']@V[:,w.real.argmax()].real; r*=np.sign(c.mean@r); j=c.J@r; e=(c.s.o.ev(np.array([x0]))@j)[0]; o=c.xs>=x0; a,b=c.ev@r,c.ev@j; k=a[~o]/e/(c.xs[~o]/x0)**p; return ((a/b)[o].min(),(a/b)[o].max(),k.min(),k.max(),c.xs[~o][k.argmin()],c.xs[~o][k.argmax()])
    def image(c,d,x0,K,p=1.):
        """exact range over the cone of the four quotients of the image, one linear program each (imgN.py)"""
        m,M,al,be=K; X=c.X; ix=c.ix; Q=c.S[d]; wc=((X[X<x0]/x0)**p)[:,None]; P=c.po[:,ix]*X; T=c.f[d]['N']; f=T@P; j=c.J@f; e0=c.s.o.ev(np.array([x0]))[0]; e=e0@j; t=f[ix]; jj=j[ix]; o=X>=x0
        A=np.vstack([(t[o]-m*jj[o])/X[o][:,None],(M*jj[o]-t[o])/X[o][:,None],be*wc*e-t[~o],t[~o]-al*wc*e]); A/=abs(A).max(1)[:,None]; one=c.mean@f; bad=[0]
        def lp(g,nr):
            a=abs(g).max(); r=linprog(g/a,A_ub=-A,b_ub=np.zeros(len(A)),A_eq=nr[None],b_eq=[1.],bounds=(-1e6,1e6),method='highs')
            if r.status not in (0,3): bad[0]+=1
            return r.fun*a if r.status==0 else -np.inf if r.status==3 else np.nan
        T2=T@Q@P; J2=c.J@T2; T2x,J2x=c.ev@T2,c.ev@J2; e2=e0@J2; g=lp(c.mean@T2,one); out=dict(gain=g,rate=(np.log(abs(c.w[0]))+np.log(g))/c.H if g>0 else None); oo=c.xs>=x0
        if not lp(e2,one)>0 or min(lp(J2x[a],one) for a in np.where(oo)[0][::6])<=0: return dict(out,ok=False,why='image has JN<=0',bad=bad[0])
        xs=c.xs; O=np.array([(lp(T2x[a],J2x[a]),-lp(-T2x[a],J2x[a])) for a in np.where(oo)[0]]); I=np.array([(lp(T2x[a],e2),-lp(-T2x[a],e2)) for a in np.where(~oo)[0]])/((xs[~oo]/x0)**p)[:,None]
        R=[O[:,0].min(),O[:,1].max(),I[:,0].min(),I[:,1].max()]; at=[xs[oo][O[:,0].argmin()],xs[oo][O[:,1].argmax()],xs[~oo][I[:,0].argmin()],xs[~oo][I[:,1].argmax()]]
        return dict(out,ok=bool(R[0]>m and R[1]<M and R[2]>al and R[3]<be and g>0),R=[float(v) for v in R],at=[float(v) for v in at],bad=bad[0])
def fmt(w,H): return ' '.join('%+.4f(%s)'%(np.log(abs(z))/H,('-' if z.real<0 else '+') if abs(z.imag)<1e-6*abs(z) else '%.2fpi'%(np.angle(z)/np.pi)) for z in w)
if __name__=='__main__':
    a=sys.argv; ds=[float(v) for v in a[3].split(',')]; ks=[float(v) for v in a[4].split(',')]; K=tuple(float(v) for v in a[5].split(':')) if len(a)>5 else None; p=float(a[6]) if len(a)>6 else 1.; os.makedirs(D0+'/res',exist_ok=True)
    for nm in a[2].split(','):
        c=CN(nm,ds); print('case',nm,'nx',c.s.nx,'H %.5f min rho_c %.6f at phase %.4f'%(c.H,c.rcmin,c.tmin),'rates(sign)',fmt(c.w[:4],c.H),flush=True)
        for d in ds:
            for kap in ks:
                x0=kap*c.rc(c.t0[d]); b=c.mode(d,x0,p); print('  delta %.2f kap %.2f x0 %.6f p %g | mode: min %.3f max %.3f lower core %.3f (x/x0 %.3f) upper core %.3f (%.3f)'%(d,kap,x0,p,*b[:3],b[4]/x0,b[3],b[5]/x0),flush=True)
                if a[1]=='image':
                    f=D0+'/res/%s_%g_%g_%s_%g.json'%(nm,d,kap,a[5].replace(':','_'),p)
                    if os.path.exists(f): r=json.load(open(f))
                    else: r=c.image(d,x0,K,p); json.dump(r,open(f,'w'))
                    print('    cone',K,'INVARIANT' if r['ok'] else 'not invariant','gain %.4f rate>=%s'%(r['gain'],'%.3f'%r['rate'] if r['rate'] else '-'),'image: min %.3f max %.3f lower %.3f upper %.3f at x/x0'%tuple(r['R']) if 'R' in r else r['why'],np.round(np.array(r.get('at',[]))/x0,3),'unsolved',r['bad'],flush=True)
