"""Widths and margins in the label l_t(psi)=0 (quotient by the shift, l_t = least squares of N on N[V] on (0,x_i(t))) or in the old label, with the weight x^delta.
Initial width w0*om(x), om=(x/x_n)^delta, x_n=1 (NRM=1) or x_i(t0) (NRM=i). usage: LAB=6 close.py name:ref label(N|T|old) w0s deltas [NRM]"""
from quotker import *; from margins import defect; from scipy.interpolate import CubicSpline as CS
class Hat:
    """adapter: comparison functions psi^* and kernels of the quotient in the interface of kern.widths"""
    def __init__(h,o,ell='N',g_=None):
        n=o.n; h.o0=o; [setattr(h,k,getattr(o,k)) for k in 'n dt X K I lo xi rc new t H lam c xf'.split()]; F0=o.F; F=h.F=dict(F0); h.xg=np.zeros(n+1); b=h.b=np.zeros(n+1)
        for j in range(n+1):
            a=np.arange(o.lo[j],o.I[j]+1); x=o.X[j,a]; f=lambda y:F0[y][j,a]; w=np.gradient(np.log(x)); g=(lambda t,m:(2*f('th')*t-f('a')*m)/x) if ell=='N' else (lambda t,m:t*np.sqrt(x)); u,v=g(f('tau'),f('m')),g(f('tV'),f('mV')); b[j]=(u*v*w).sum()/(v*v*w).sum()
        B=b[:,None]; F['tau']=F0['tau']-B*F0['tV']; F['m']=F0['m']-B*F0['mV']; F['kh']=F0['kh']-B*F0['kV_']; db=np.gradient(b,o.dt,edge_order=2)+o.lam*b; F['k']=np.full_like(F0['k'],np.nan); h.kv=[]
        for j in range(n+1):
            a=np.arange(o.lo[j],o.K); x=o.X[j,a]; C=cum0((1+F0['a'][j,a])*F0['mV'][j,a],x); F['k'][j,a]=F0['k'][j,a]+db[j]-b[j]*((1-F0['a'][j,-1])+C[-1]-C)
        h.rho,h.chi,h.eta=F['tau']/F['m'],F['kh']/F['m'],F['k']/F['m']
        r=[]                                              # check of (1.5) for psi^* by differences along rays
        for j in range(n//10,n,n//10):
            k=np.arange(o.I[j],o.K-1); D_=lambda f:(f[j+1,k]-f[j-1,k])/(2*o.dt)+o.lam*f[j,k]; Bx=F['B'][j,k]/o.X[j,k]; f=lambda q:F[q][j,k]; e1=D_(F['tau'])-Bx*(f('a')*f('tau')-f('kh')+(1+f('a'))*f('th')*f('m')-f('Tth')*f('k')); e2=D_(F['m'])-Bx*((1+f('a'))*f('m')-2*f('ka')*f('kh')-f('P2')*f('k')); r.append((abs(e1).max()/abs(f('tau')).max(),abs(e2).max()/abs(f('m')).max()))
        h.res=np.array(r); h.ok=all((F['m'][j,o.I[j]:]>0).all() for j in range(n+1)); h.pmin=min((F['m'][j,o.I[j]:]/F['m'][j,-1]).min() for j in range(n+1))
class QA: pass
def kernels(o,ell):
    """KQ with label rates, columns (core data, r, e=0)"""
    q=KQ(o,ell=ell,norm='m'); n=o.n; a=QA(); z=np.zeros((n+1,n+1)); a.N0=q.N0; a.Kc=np.c_[q.Kc,z]; a.Ke=np.c_[q.keta,z]; a.end=(q.xe,np.c_[q.Pe,np.zeros((len(q.xe),n+1))]); return a
def widthsd(o,q,w0,om=None,beta=.5,fac=1.,it=3,boost=1.):
    """kern.widths with initial width w0*om(x) (copied; surplus removed). om normalized arbitrarily"""
    n,dt,F,X=o.n,o.dt,o.F,o.X; N0=q.N0; om=om or (lambda x:1+0*x); oi=om(o.xi[0]); bw=np.r_[np.full(N0,beta*oi),np.ones(2*(n+1))][None,:]; Ka=abs(q.Kc)*bw; Kb=abs(q.Ke)*bw; ins=o.xg<o.xi*(1-1e-12); wi,wr,we_,G=(np.zeros(n+1) for _ in range(4)); a=np.arange(o.I[0],o.K); w=w0*om(X[0,a]); loss=0; nu=F['B'][0,o.lo[0]]/F['B'][0,o.I[0]]*beta*w0*oi; mx=[]; tr=[]
    dx=np.gradient(o.xi,dt); sp=np.array([max(0,dx[j]-o.xi[j]+F['B'][j,o.I[j]])/o.xi[j] if o.new[j] else 0. for j in range(n+1)])
    def rhs(j,a,w,ci,ei):
        x=X[j,a]; l=np.log(x); f=lambda y:F[y][j,a]; th,ka,A,B,P2=f('th'),f('ka'),f('a'),f('B'),f('P2'); r,c,e=o.rho[j,a],o.chi[j,a],o.eta[j,a]
        E=cumt(1-2*th*r+2*abs(th)*w,l); wc=np.exp(E)*(ci+cumt(abs(1-2*th*c)*w*np.exp(-E),l)); S=2*abs(th*e)*w; lg=np.log(max(o.xg[j],o.xi[j])); E1=cumt(1+A-2*th*r+2*abs(th)*w,l); J=cumt(S*np.exp(-E1),l); up=np.exp(E1)*(ei+J if ins[j] else J-np.interp(lg,l,J)); E2=cumt(1+A-2*th*r-2*abs(th)*w,l); J=cumt(S*np.exp(-E2),l); dn=np.exp(E2)*(np.interp(lg,l,J)-J); we=np.maximum(np.where((l>=lg)|ins[j],up,dn),0)
        return (B/x)*((-1+2*ka*c+P2*e+2*abs(ka)*wc+abs(P2)*we)*w+abs(2*ka*r-1)*wc+abs(P2*r-f('Tth'))*we),wc,we
    def gam(j,wr,wc,we): I=o.I[j]; x,B,th,ka,P2=X[j,I],F['B'][j,I],F['th'][j,I],F['ka'][j,I],F['P2'][j,I]; return B/x*(2*abs(ka)*wc+abs(P2)*we)+2*abs(th)*wr*sp[j]
    app=lambda M,j:(lambda g:fac*(M[j,:N0].sum()*w0*np.exp(G[j])+(M[j,N0:N0+j+1]*wr[:j+1]*g).sum()+(M[j,N0+n+1:N0+n+2+j]*we_[:j+1]*g).sum()))(np.exp(G[j]-G[:j+1])); eta=lambda j:app(Kb,j) if ins[j] else 0.
    wr[0]=w[0]; wi[0]=fac*(Ka[1,:N0].sum()*w0+2*nu); R0,wc,we=rhs(0,a,w,wi[0],eta(0)); we_[0]=we[0]; g0=gam(0,wr[0],wi[0],we[0]); mx.append((w/om(X[0,a])).max())
    for j in range(n):
        a1=np.arange(o.I[j+1],o.K); s=a1[0]-a[0]; b=(w+dt/2*R0)[s:]; w1=(w+dt*R0)[s:]; G[j+1]=G[j]+dt*g0; wi[j+1]=wi[j]; we_[j+1]=we_[j]
        for r in range(it+1):
            wr[j+1]=w1[0]; wi[j+1]=app(Ka,j+1); R1,wc,we=rhs(j+1,a1,w1,wi[j+1],eta(j+1)); we_[j+1]=we[0]; g1=gam(j+1,w1[0],wi[j+1],we[0]); G[j+1]=G[j]+dt/2*(g0+g1); w1=np.maximum(b+dt/2*R1,0)
            if not np.isfinite(w1).all() or w1.max()>1e3*max(1,om(o.xi[0]),om(1.)): return dict(ok=False,t=o.t[j+1],mx=np.array(mx)/w0)
        w,a,R0,g0=w1,a1,R1,g1; x=X[j+1,a]; mx.append((w/om(np.maximum(x,o.xi[0]))).max()); loss+=dt*(2*abs(F['ka'][j+1,-1])*wc[-1]+abs(F['P2'][j+1,-1])*we[-1])
    g=np.exp(G[n]-G); xc,E=q.end; E=abs(E); co=E[:,:N0].sum(1)*beta*oi*w0*np.exp(G[n])+E[:,N0:N0+n+1]@(wr*g)+E[:,N0+n+1:]@(we_*g); x=X[n,a]
    return dict(ok=True,w=w/om(x)/w0,x=x,wr=wr/w0,wi=wi/w0,we=we_/w0,mx=np.array(mx)/w0,out=(w/om(x)).max()/w0,cor=co.max()/w0/beta/oi,loss=loss,intw=np.trapezoid(abs(F['th'][n,a])*w,np.log(x)))
def defh(h,w0,beta,om):
    s=h.c.sg0; n=h.n; I0,In=h.I[0],h.I[n]; a=np.arange(I0,h.K); b=np.arange(h.lo[n],h.K); x=h.X[0,a]; r1=CS(np.r_[0,h.X[n,b]],np.r_[0,h.F['tau'][n,b]])(x)/CS(np.r_[0,h.X[n,b]],np.r_[0,h.F['m'][n,b]])(x); do=(abs(h.rho[0,a]-s*r1)/om(x)).max()/w0
    c=np.arange(h.lo[0],I0+1); t0=h.F['tau'][0,c]/h.F['m'][0,I0]; t1=CS(np.r_[0,h.X[n,b]],np.r_[0,h.F['tau'][n,b]])(h.X[0,c])/h.F['m'][n,In]; return do,abs(t0-s*t1).max()/(beta*w0*om(h.xi[0]))
def case(nm,ref,lab,g=3.,gfun=None):
    o=G(nm,g,ref,START,gam=GAM,gfun=gfun)
    if lab=='old': q=KR(o); return o,q
    h=Hat(o,lab); return h,kernels(o,lab)
def verdict(o,q,w0,d=0.,nrm='1',beta=.5,fac=1.):
    om=(lambda x:np.asarray(x)**d) if nrm=='1' else (lambda x:(np.asarray(x)/o.xi[0])**d); r=widthsd(o,q,w0,om,beta,fac); do,dc=defh(o,w0,beta,om); gr=np.log(o.F['m'][o.n,-1]/o.F['m'][0,-1])/o.H+o.lam
    if not r['ok']: return dict(ok=False,t=r['t'],do=do,dc=dc,mx=r['mx'].max(),close=False)
    return dict(r,do=do,dc=dc,K3=r['out']+do,K2=r['cor']+dc,rate=gr-r['loss']/o.H,mxx=r['mx'].max(),close=r['out']+do<1 and r['cor']+dc<1 and gr-r['loss']/o.H>1)
if __name__=='__main__':
    lab=sys.argv[2]; W=[float(v) for v in sys.argv[3].split(',')]; Ds=[float(v) for v in sys.argv[4].split(',')]; nrm=sys.argv[5] if len(sys.argv)>5 else '1'
    for a in sys.argv[1].split(','):
        nm,ref=a.split(':'); o,q=case(nm,float(ref),lab); s=o.t-tfront(o); n=o.n; k=abs(q.Kc[:,q.N0:]).sum(1); e=abs(q.Ke[:,q.N0:]).sum(1)
        print('%-7s label %s | '%(a,lab)+('residual of (1.5) for psi^*: median %.0e max %.0e, m^*>0: %s, min m^*/m*_C %.3f | '%(np.median(o.res),o.res.max(),o.ok,o.pmin) if lab!='old' else '')+'kernel maxima chi %.3f at %.2f, eta %.3f at %.2f'%(k.max(),s[k.argmax()],e.max(),s[e.argmax()]),flush=True)
        for d in Ds:
            for w0 in W:
                v=verdict(o,q,w0,d,nrm); print('    delta %.2f w0 %-6g '%(d,w0)+('(K3) %.4f [defect %.4f] (K2) %.4f [%.4f] growth of the width %.2f rate %.3f %s'%(v['K3'],v['do'],v['K2'],v['dc'],v['mxx'],v['rate'],'closes' if v['close'] else 'FAILS') if v['ok'] else 'unbounded at t-t_f=%.2f [defects %.4f %.4f]'%(v['t']-tfront(o),v['do'],v['dc'])),flush=True)
