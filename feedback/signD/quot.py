"""Background-only quotient lam_h = <int gamma theta Theta_S>/<int gamma theta^2> (time means), V h = S/c, so <h,Vh>/<h,h> = lam_h/c.
Identity tested: int gamma theta Theta_S dx = 1/2 int (mdot/x)[gamma^2 theta^2 + K1^2-(K1-K)^2]dx, K=int_0^x gamma theta dy/y, mdot = response to delta h=h (>=0)."""
from core import *
from kernel import ops
def quot(nm,d,nt=32,X=12.):
    b=make(nm,X,d); I=b.C[-1]; num=den=ds=dn=0; err=0; neg=1e9; Z=[]
    for k in range(nt):
        t=b.t0+k*b.H/nt; c=b.co(t); w=b.wt(t); T=b.x[:,None]*b.E1; ThS=T@(b.L(t,parts=True)[2]@w); W=I*c['gam']*b.e; n1=(W*c['th']*ThS).sum(); md=ops(b,t)[0]@w; K=b.C@(c['gam']*c['tx']*b.e); br=c['gam']**2*c['th']**2+K[-1]**2-(K[-1]-K)**2; n2=.5*(I*md*br*b.e).sum()
        err=max(err,abs(n1-n2)/abs(n2)); num+=n2; den+=(W*c['th']**2).sum(); neg=min(neg,br.min()/br.max()); Z.append((n2/(W*c['th']**2).sum(),c['a']))
    return dict(name=nm,d=d,lamh=num/den,err=err,brmin=neg,a=np.mean([z[1] for z in Z]),lmin=min(z[0] for z in Z),th2=den/nt,M=float(abs(b.S['h'][0]).max()) if b.alt else None)
if __name__=='__main__':
    N=['path %g'%s for s in (.3,.4,.5,.6,.7,.8,.9,.95,1.)]+ROUGH+CSS+['css %.10f'%K for K in (.8093510178,.8395110413,.8615061528)]
    for d in (.05,.025):
        for nm in N: r=quot(nm,d); open(HERE+'/quot.jsonl','a').write(json.dumps(r)+'\n'); print({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()},flush=True)
