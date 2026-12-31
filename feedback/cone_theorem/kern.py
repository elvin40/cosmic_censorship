"""Core response. Xi=psi-g psi*, g=m_i[psi]/m_i[psi*], satisfies on 0<x<x_i(t): D Xi=L Xi-g' psi* - g e V, m_i[Xi]=0, tau_i[Xi]=g m*_i drho, e=m*_i deta (label rate at x_i). So
 dchi(x_i,t)=int K_rho(t,s) (g(s)/g(t)) drho(x_i,s) ds + int K_eta(t,s) (g(s)/g(t)) deta(x_i,s) ds + K_0(t) (initial core).
K depends on the background on the core and on psi* only. Unknown: tau on the rays of the core; (2.1) along rays, integrals in x by the trapezoidal rule.
Outer widths: equality in (J1)-(J3), with w_chi(x_i,t) from the kernels: no information on the flow of the perturbation is used."""
from resp import *
Q0=float(os.environ.get('Q0','1')); START=int(os.environ.get('START','0'))   # 0: trajectory of psi_1 (background only), 1: leading mode
LAB=os.environ.get('LAB','0'); GAM=None if LAB=='i' else float(LAB)
def cmat(l0,x,f0first=True):
    """matrix C with (C f)_k=int_0^{x_k} f dy, trapezoidal rule, f(0)=0"""
    n=len(x); d=np.diff(np.r_[0,x]); C=np.zeros((n,n)); 
    w=np.tril(np.ones((n,n)),-1)*(np.r_[d[1:],0]/2+d/2)[None,:]; w[np.arange(n),np.arange(n)]=d/2; return w
class KR:
    def __init__(q,o,core_end=True):
        q.o=o; n,dt,F,X=o.n,o.dt,o.F,o.X
        def ops(j):
            a=np.arange(o.lo[j],o.I[j]+1); x=X[j,a]; f=lambda y:F[y][j,a]; B,th,ka,A,Tt=f('B'),f('th'),f('ka'),f('a'),f('Tth'); C=cmat(0,x); M=(C*(2*th*B)[None,:])/(x*B)[:,None]
            Y=-((1+A)*ka)[:,None]*M; Y[np.arange(len(a)),np.arange(len(a))]+=1; W=C/x[None,:]; d0=x[0]/2; W[:,0]+=d0/x[0]         # f/y at 0 = f_1/x_1
            Kh=(W*B[None,:])@Y/B[:,None]; Ck=(C/x[None,:]*(1+A)[None,:])@M; g=o.xg[j]; ins=g<x[-1]; ref=Ck[-1] if not ins else (Ck[0]*(g/x[0])**2 if g<=x[0] else (lambda i:Ck[i-1]+(Ck[i]-Ck[i-1])*(g-x[i-1])/(x[i]-x[i-1]))(np.searchsorted(x,g))); k=ref[None,:]-Ck; ek=k[-1]*ins
            R=(B/x)[:,None]*(-Kh+((1+A)*th)[:,None]*M-Tt[:,None]*k); R[np.arange(len(a)),np.arange(len(a))]+=(B/x)*A-o.lam; return a,x,R,M[-1],Kh[-1],-(B/x)*Tt*(not ins),ek
        a,x,R,mi,ki,sv,ek=ops(0); N0=len(a); ncol=N0+2*(n+1); ts=F['tau'][0]; P=np.zeros((o.K,ncol)); ms=F['m'][0,o.I[0]]; wt=q.wt=lambda y:Q0+(1-Q0)*y; P[a,np.arange(N0)]=wt(x/x[-1])*ms
        cr=lambda j:N0+j; ce=lambda j:N0+n+1+j; q.N0=N0
        def proj(P,a,mi,tst): al=(mi@P[a])/(mi@tst[a]); P[a]-=np.outer(tst[a],al)
        proj(P,a,mi,ts); q.Kc=np.zeros((n+1,ncol)); q.Kc[0]=ki@P[a]/ms; q.Ke=np.zeros((n+1,ncol)); q.Ke[0]=ek@P[a]/ms; q.err=[]
        for j in range(n):
            a1,x1,R1,mi1,ki1,sv1,ek1=ops(j+1); old=P[a]; Y=old+dt/2*(R@old); ej=-sv*0; Y[:,ce(j)]+=dt/2*sv*F['m'][j,o.I[j]]; rhs=np.zeros((len(a1),ncol)); ia=np.searchsorted(a,a1[a1<=a[-1]]); nn=len(ia); rhs[:nn]=Y[ia]; rhs[:nn,ce(j+1)]+=dt/2*sv1[:nn]*F['m'][j+1,o.I[j+1]]; ts=F['tau'][j+1,a1]; ms=F['m'][j+1,o.I[j+1]]; S=np.eye(len(a1))-dt/2*R1
            if nn<len(a1):                                # a new ray on x_i: tau given
                S[-1]=0; S[-1,-1]=1; rhs[-1]=0; rhs[-1,cr(j+1)]=ms; u=np.zeros(len(a1)); u[-1]=ts[-1]; Z=np.linalg.solve(S,np.c_[rhs,u]); y,z=Z[:,:-1],Z[:,-1]; al=(mi1@y)/(mi1@ts-mi1@z); N_=y+np.outer(z-ts,al)
            else: y=np.linalg.solve(S,rhs); N_=y-np.outer(ts,(mi1@y)/(mi1@ts))
            P[:]=0; P[a1]=N_; q.Kc[j+1]=ki1@N_/ms; q.Ke[j+1]=ek1@N_/ms; a,x,R,mi,ki,sv=a1,x1,R1,mi1,ki1,sv1
            if j%50==0: q.err.append((mi1@ts/ms-1,ki1@ts/ms/o.chi[j+1,o.I[j+1]]-1))
        q.end=(x/x[-1],P[a]/ms/wt(x/x[-1])[:,None]); q.ce,q.cr=ce,cr
def widths(o,q,w0,fac=1.,it=3,beta=1.,core0=None,verb=False,wc_only=None,mu=0.,sing=True,boost=1.):
    """marches (J1)-(J3)+(K1). returns dict"""
    n,dt,F,X=o.n,o.dt,o.F,o.X; N0=q.N0; bw=np.r_[np.full(q.N0,beta),np.ones(2*(o.n+1))][None,:]; Ka=abs(q.Kc)*bw; Kb=abs(q.Ke)*bw; ins=o.xg<o.xi*(1-1e-12); wi=np.zeros(n+1); wr=np.zeros(n+1); we_=np.zeros(n+1); G=np.zeros(n+1); a=np.arange(o.I[0],o.K); w=np.full(len(a),w0); R0=None; loss=0; mx=[]; init=(X[0,o.lo[0]:o.I[0]+1]*0+w0)
    # (K1'): w_chi(t,x_i) ~ alpha+nu*log(dt/(t-t0)) on the first step; its integral is dt*(alpha+nu); the trapezoidal rule gives it if the value at t0 is replaced by alpha+2nu, nu=beta*w0*B(t0,0)/B_i
    ell=1+np.maximum(0,-np.log(np.maximum(np.arange(n+1)*dt,1e-300))); ell[0]=ell[1]+2; nu=F['B'][0,o.lo[0]]/F['B'][0,o.I[0]]*beta*w0; mu=mu*w0; Bst=np.ones(n+1); Bst[:11]=boost
    def rhs(j,a,w,wchi_i,we_i):
        x=X[j,a]; l=np.log(x); f=lambda y:F[y][j,a]; th,ka,A,B,P2=f('th'),f('ka'),f('a'),f('B'),f('P2'); r,c,e=o.rho[j,a],o.chi[j,a],o.eta[j,a]
        E=cumt(1-2*th*r+2*abs(th)*w,l); wc=np.exp(E)*(wchi_i+cumt((abs(1-2*th*c)*w+mu*ell[j])*np.exp(-E),l))
        S=2*abs(th*e)*w+mu*ell[j]; lg=np.log(max(o.xg[j],o.xi[j])); E1=cumt(1+A-2*th*r+2*abs(th)*w,l); J=cumt(S*np.exp(-E1),l); up=np.exp(E1)*(we_i+J if ins[j] else J-np.interp(lg,l,J)); E2=cumt(1+A-2*th*r-2*abs(th)*w,l); J=cumt(S*np.exp(-E2),l); dn=np.exp(E2)*(np.interp(lg,l,J)-J); we=np.where((l>=lg)|ins[j],up,dn); we=np.maximum(we,0)
        return (B/x)*((-1+2*ka*c+P2*e+2*abs(ka)*wc+abs(P2)*we)*w+abs(2*ka*r-1)*wc+abs(P2*r-f('Tth'))*we+mu*ell[j]),wc,we
    def gam(j,wr,wc,we): I=o.I[j]; x,B,th,ka,P2=X[j,I],F['B'][j,I],F['th'][j,I],F['ka'][j,I],F['P2'][j,I]; return B/x*(2*abs(ka)*wc+abs(P2)*we)+2*abs(th)*wr*q.sp[j]
    if not hasattr(q,'sp'): dx=np.gradient(o.xi,dt); q.sp=np.array([max(0,dx[j]-o.xi[j]+F['B'][j,o.I[j]])/o.xi[j] if o.new[j] else 0. for j in range(n+1)])
    def app(M,j): g=np.exp(G[j]-G[:j+1]); return mu*ell[j]+fac*(Bst[j]*M[j,:N0].sum()*w0*np.exp(G[j])+(M[j,N0:N0+j+1]*wr[:j+1]*g).sum()+(M[j,N0+n+1:N0+n+2+j]*we_[:j+1]*g).sum())
    chi_i=lambda j:app(Ka,j); eta_i=lambda j:app(Kb,j) if ins[j] else 0.
    wr[0]=w0; wi[0]=(mu*ell[0]+fac*Bst[0]*(Ka[1,:N0].sum()*w0+2*nu)) if sing else chi_i(0); R0,wc,we=rhs(0,a,w,wi[0],eta_i(0)); we_[0]=we[0]; g0=gam(0,w0,wi[0],we[0]); mx.append((w.max(),wc.max(),we.max()))
    for j in range(n):
        a1=np.arange(o.I[j+1],o.K); s=a1[0]-a[0]; b=(w+dt/2*R0)[s:]; w1=(w+dt*R0)[s:]; G[j+1]=G[j]+dt*g0; wi[j+1]=wi[j]; we_[j+1]=we_[j]
        for r in range(it+1):
            wr[j+1]=w1[0]; wi[j+1]=chi_i(j+1); R1,wc,we=rhs(j+1,a1,w1,wi[j+1],eta_i(j+1)); we_[j+1]=we[0]; g1=gam(j+1,w1[0],wi[j+1],we[0]); G[j+1]=G[j]+dt/2*(g0+g1); w1=np.maximum(b+dt/2*R1,0)
            if not np.isfinite(w1).all() or w1.max()>1e3: return dict(ok=False,t=o.t[j+1],wi=wi/w0,wr=wr/w0,mx=np.array(mx)/w0,we=we_/w0)
        w,a,R0,g0=w1,a1,R1,g1; mx.append((w.max(),wc.max(),we.max())); q.last=(wc[-1],we[-1]); loss+=dt*(2*abs(F['ka'][j+1,-1])*wc[-1]+abs(F['P2'][j+1,-1])*we[-1])
    g=np.exp(G[n]-G); xc,E=q.end; E=abs(E); co=E[:,:N0].sum(1)*beta*w0*np.exp(G[n])+E[:,N0:N0+n+1]@(wr*g)+E[:,N0+n+1:]@(we_*g)
    return dict(ok=True,w=w/w0,wi=wi/w0,wr=wr/w0,we=we_/w0,mx=np.array(mx)/w0,core=co/w0,xc=xc,out=(w.max()+mu)/w0,cor=(co.max()+mu)/w0/beta,rate=o.lam-loss/o.H,G=G)
def show(o,r,m=16):
    k=np.linspace(0,o.n,m+1).astype(int); print('     t      ',' '.join('%7.2f'%o.t[j] for j in k)); 
    for nm,v in (('w_rho(xi)',r['wr']),('w_chi(xi)',r['wi']),('w_eta(xi)',r['we']),('max w_rho',np.r_[r['mx'][:,0],np.zeros(o.n+1-len(r['mx']))])): print('    %-10s'%nm,' '.join('%7.3g'%v[j] for j in k))
if __name__=='__main__':
    import time
    for a in sys.argv[1:]:
        nm,g,ref,st=(a.split(':')+['1','1'])[:4]; t=time.time(); o=G(nm,float(g),float(ref),int(st),gam=GAM); q=KR(o); n=o.n; w=np.ones(n+1); Kr=abs(q.Kc[:,q.N0:q.N0+n+1]).sum(1); Ke=abs(q.Kc[:,q.N0+n+1:]).sum(1); K0=abs(q.Kc[:,:q.N0]).sum(1); k=np.linspace(0,n,17).astype(int)
        print(a,'m>0',o.ok,'comparison trajectory in the discrete operators: m, chi rel. error %.1e %.1e'%tuple(np.abs(np.array(q.err)).max(0)),'%.0fs'%(time.time()-t)); print('    |K_rho|   ',' '.join('%7.3g'%Kr[j] for j in k),'max %.3g'%Kr.max()); print('    |K_eta|   ',' '.join('%7.3g'%Ke[j] for j in k),'max %.3g'%Ke.max()); print('    |K_rho>eta|',' '.join('%7.3g'%abs(q.Ke[:,q.N0:q.N0+n+1]).sum(1)[j] for j in k)); print('    |K_0|     ',' '.join('%7.3g'%K0[j] for j in k))
        for w0 in (1e-5,.01):
            for fac in (0.,1.):
                r=widths(o,q,w0,fac); print('  w0 %g factor %.0f:'%(w0,fac),'outer %.3f core %.3f rate %.2f max %.1f'%(r['out'],r['cor'],r['rate'],r['mx'][:,0].max()) if r['ok'] else 'unbounded at t=%.2f'%r['t']); show(o,r) if fac==1 else 0
        sys.stdout.flush()
