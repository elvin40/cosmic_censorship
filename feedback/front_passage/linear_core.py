"""Small-width limit of enclose.py without linear programs: wi(t)/w0 = l1 norm of the row d(chi(x_i,t))/d(rho-deviation at t0), exact flow. Then the outer comparison system with that wi.
Test perturbations: dtau=rho-deviation: |drho|<=w0 (x>=x_i), |d(tau/m_i)|<=w0 x/x_i (x<x_i). usage: name g nodes(factor)"""
from enclose import *
def setup(nm,g,nt=161,**k):
    o=R(nm,g,nx=int(os.environ.get('NX','400')),**k); n=o.n; tj=sorted(set(np.linspace(0,n,nt).round().astype(int))); q=Core(o,nm,tj); s=o.c.s; x=s.x; r=q.rows[0]; xi=o.xi[0]; out=(x>=xi); lx=np.log(np.maximum(x,1e-9)); rs=np.where(out,np.interp(lx,o.l,o.rho[0]),0); ms=np.interp(lx,o.l,o.m[0])
    U=path(nm)[2]; ps=U[0]*o.s0-o.cc[0]*q.fl(0)*o.c.shift(o.K[0]); taus=(s.Th@ps); mstar=q.fl(0)*o.c.Rm(o.K[0])@ps; mi=(s.o.ev(np.array([xi]))@mstar)[0]
    # dtau = D(u) + tau* s , u=local width * mu, s = dm/m* outside, 0 inside; dm=M dtau
    sc=np.where(out,mstar,mi*x/xi); Mt=o.s0*r['M']; J=np.where(out[:,None],Mt/np.where(out,mstar,1)[:,None],0.); n0=s.nx-1; Y=np.linalg.solve(np.eye(n0)-J[1:]*taus[None,1:],J[1:]*sc[None,1:]); E=np.diag(sc[1:])+taus[1:,None]*Y      # dtau(nodes 1..)=E * unit widths
    return o,q,tj,E
def rows(o,q,tj,E):
    W=[]
    for j in tj:
        r=q.rows[j]; cs=np.interp(np.log(o.xi[j]),o.l,o.chi[j]); ms=np.interp(np.log(o.xi[j]),o.l,o.m[j]); W.append(abs((r['ki']-cs*r['mi'])@E).sum()/ms)
    j=o.n; r=q.rows[j]; s=o.c.s; x=s.x; tr=q.star(j); ms=np.interp(np.log(o.xi[j]),o.l,o.m[j]); inn=np.where((x>0)&(x<o.xi[j]))[0]; co=np.array([abs((r['T'][a]-tr[a]*r['mi'])@E).sum()/ms/(x[a]/o.xi[j]) for a in inn]); return np.array(W),x[inn]/o.xi[j],co
if __name__=='__main__':
    nm=sys.argv[1]
    for g in (float(v) for v in sys.argv[2].split(',')):
        o,q,tj,E=setup(nm,g); W,xc,co=rows(o,q,tj,E); print(nm,'x_i=%.1f rho_c (max x_i/rho_c %.2f, max x_i %.3f), nx %d'%(g,(o.xi/o.rc).max(),o.xi.max(),o.c.s.nx),'m>0 on x>=x_i:',o.pos,'\n   wi(t)/w0:',' '.join('%.1f:%.2g'%(o.t[j],v) for j,v in list(zip(tj,W))[::8]),'(max %.3g at %.2f)'%(W.max(),o.t[tj[W.argmax()]]),'\n   core at t0+H relative to its bound: max %.3g at x/x_i %.3f; for x>.1 x_i: %.3g'%(co.max(),xc[co.argmax()],co[xc>.1].max()),flush=True)
        if not o.pos: continue
        wi=np.interp(np.arange(o.n+1),tj,W)
        for fac in (0,1.,1.5,2.,3.):
            s_=''
            for w0 in (1e-4,.02,.05,.1,.2,.3):
                w,loss,H=outer(o,w0,fac*w0*wi); s_+=' w0=%g: %s'%(w0,'%.3f (max %.1f, rate %.2f)'%(w[o.mask[o.n]].max()/w0,max(H)/w0,o.lam-loss/o.c.H) if w is not None else 'unbounded')
            print('   factor %.1f on wi | outer width at t0+H / w0:'%fac+s_,flush=True)
