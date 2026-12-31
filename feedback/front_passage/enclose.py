"""Closure test. Cone at t0 (shift .6):  K = { psi : for some c, psi'=psi-cV has m'>0 on [x_i,1], |tau'-rho* m'|<=w0 m' (x>=x_i), |tau'-r*(x) m'(x_i)|<=w0 (x/x_i) m'(x_i) (x<x_i) },  x_i=g rho_c, r*=tau*/m*(x_i).
(1) wi(t) = exact range of |chi-chi*| at x_i(t) over K (linear programs; the flow is used only here), chi=dkappa/m.
(2) outer region, front included: widths by the comparison system of the report (nonlinear, only background and comparison functions), from w0 and wi(t).
(3) core at t0+H: exact range over K (linear programs), relative to the bound.   Closed if the outer width and the core range at t0+H are below 1 (relative).
usage: name g w0list peak time of wi (extra time samples there)"""
from ratio2 import *; from scipy.optimize import linprog
def outer(o,w0,wi):
    """returns final width profile, gain bound: int (2|ka| wchi+|P2| weta) at C, ok"""
    F=o.F; x,l,dt=o.x,o.l,o.dt; dl=np.diff(l); w=np.full(len(x),w0)*1.; loss=0; H=[]
    for j in range(o.n):
        f=lambda y:F[y][j]; th,ka,a,B=f('th'),f('ka'),f('a'),f('B'); rh,ch,et=o.rho[j],o.chi[j],o.eta[j]; i0=np.argmax(o.mask[j]); n=len(x); wc=np.zeros(n); wc[i0]=wi[j]; A=1-2*th*rh+2*abs(th)*w; S=abs(1-2*th*ch)*w
        for i in range(i0,n-1): h=dl[i]; wc[i+1]=((1+A[i]*h/2)*wc[i]+h/2*(S[i]+S[i+1]))/(1-A[i+1]*h/2)
        we=np.zeros(n); g=min(max(np.searchsorted(l,o.lg[j]),i0),n-1); S=2*abs(th*et)*w; A1=1+a-2*th*rh+2*abs(th)*w; A2=1+a-2*th*rh-2*abs(th)*w
        for i in range(g,n-1): h=dl[i]; we[i+1]=((1+A1[i]*h/2)*we[i]+h/2*(S[i]+S[i+1]))/(1-A1[i+1]*h/2)
        for i in range(g,i0,-1): h=dl[i-1]; we[i-1]=((1-A2[i]*h/2)*we[i]+h/2*(S[i]+S[i-1]))/(1+A2[i-1]*h/2)
        P2=f('P2'); d=(B/x)*((-1+2*ka*ch+et*P2+2*abs(ka)*wc+abs(P2)*we)*w+abs(2*ka*rh-1)*wc+abs(rh*P2-f('Tth'))*we); loss+=dt*(2*abs(ka[-1])*wc[-1]+abs(P2[-1])*we[-1]); H.append(w[i0:].max())
        if not np.isfinite(d[i0:]).all() or w[i0:].max()>50: return None,np.inf,H
        wn=w+dt*np.where(o.mask[j],d,0); wn[:i0]=wn[i0]; w=np.interp(np.log(np.minimum(x+(B-x)*dt,1.)),l,wn)
    return w,loss,H
class Core:
    def __init__(q,o,nm,times):
        c,n=o.c,o.n; s=c.s; i=c.ph(.6); dt=o.dt; f=q.fl=lambda j:(c.sg0 if i+j>=n else 1.); I=np.eye(s.nx); po=np.linalg.pinv(np.vstack([s.Th,s.mean[None]]))[:,:s.nx][:,1:]; X=po; cr=np.zeros(X.shape[1]); q.rows={}; z=o.K
        def qr(j,Rk,a): y=np.geomspace(o.xg[j],1,300); W=s.o.ev(y); l=np.log(y); h=np.gradient(l); h[[0,-1]]=np.diff(l)[[0,-1]]/2; return ((h*(W@(1+a)))@W)@Rk
        def data(j):
            k=z[j]; Rk=f(j)*c.Rm(k); a=s.G[k]/s.B[k]-1; v=f(j)*c.shift(k); r=qr(j,Rk,a); return k,Rk,a,v,r
        k,Rk,a,v,r=data(0)
        for j in range(n+1):
            if j in times:
                Y=X-np.outer(v,cr); M=Rk@Y; T=s.Th@Y; th=f(j)*s.th[k]; B=s.B[k]; ze=-(s.o.I@((B*th)*s.o.xi))/B; Kh=(s.o.I@((B[:,None]*(T+((1+a)*ze)[:,None]*M))*s.o.xi[:,None]))/B[:,None]; e=s.o.ev(np.array([o.xi[j]])); q.rows[j]=dict(mi=o.s0*(e@M)[0],ki=o.s0*(e@Kh)[0],M=o.s0*M if j in (0,n) else None,T=o.s0*T if j in (0,n) else None)
            if j==n: break
            r0=r@X; P0=1-s.a[k]+r@v-o.lam; X=c.step(k)@X*np.exp(-o.lam*dt); k,Rk,a,v,r=data(j+1); P1=1-s.a[k]+r@v-o.lam; cr=((1+P0*dt/2)*cr-dt/2*(r0+r@X))/(1-P1*dt/2)
        q.o=o; q.c=c
    def setK(q,w0):
        o,s=q.o,q.c.s; x=s.x; r=q.rows[0]; out=(x>=o.xi[0])&(x>0); inn=(x<o.xi[0])&(x>0); rs=np.interp(np.log(x[1:]),o.l,o.rho[0]); rs=np.r_[0,rs]; tr=q.star(0); A=[]
        for sg in (1,-1): A+=[(sg*(r['T'][out]-rs[out,None]*r['M'][out])-w0*r['M'][out]),((sg*(r['T'][inn]-tr[inn,None]*r['mi'][None])-w0*(x[inn]/o.xi[0])[:,None]*r['mi'][None]))/(x[inn]/o.xi[0])[:,None]]
        q.A=np.vstack(A+[-r['M'][out]]); q.A/=abs(q.A).max(1)[:,None]; return q
    def star(q,j):
        """tau*/m*(x_i) at the nodes"""
        o,c=q.o,q.c; s=c.s; k=o.K[j]; U=path(c.key)[2]; fl=q.fl(j); p=U[j]*np.exp(-o.lam*j*o.dt)*o.s0-o.cc[j]*fl*c.shift(k); T=s.Th@p; m=fl*c.Rm(k)@p; return T/(s.o.ev(np.array([o.xi[j]]))@m)[0]
    def mx(q,num,den):
        """max of num/den over K; den>0 is checked"""
        g=lambda f,e:linprog(-f/abs(f).max(),A_ub=q.A,b_ub=np.zeros(len(q.A)),A_eq=(e/abs(e).max())[None],b_eq=[1.],bounds=(None,None),method='highs')
        r=g(num,den); return -r.fun*abs(num).max()/abs(den).max() if r.status==0 else (np.inf if r.status==3 else np.nan)
if __name__=='__main__':
    nm,g=sys.argv[1],float(sys.argv[2]); o=R(nm,g,nx=400); print(nm,'x_i=%.1f rho_c'%g,o.check(),flush=True); n=o.n; tp=float(sys.argv[4]); jp=(tp-.6)/o.dt; tj=sorted(set(np.r_[np.linspace(0,n,17),jp+np.linspace(-.3,.3,13)/o.dt].round().clip(0,n).astype(int))); q=Core(o,nm,tj); s=q.c.s; x=s.x
    for w0 in (float(v) for v in sys.argv[3].split(',')):
        q.setK(w0); W=[]; pos=[]
        for j in tj:
            r=q.rows[j]; cs=np.interp(np.log(o.xi[j]),o.l,o.chi[j]); W.append(max(q.mx(r['ki']-cs*r['mi'],r['mi']),q.mx(-(r['ki']-cs*r['mi']),r['mi']))); pos.append(-q.mx(-r['mi'],q.rows[0]['mi']))
        wi=np.interp(np.arange(n+1),tj,W); tr=q.star(n); r=q.rows[n]; inn=np.where((x<o.xi[n])&(x>.1*o.c.rc[o.K[n]]))[0][::2]; co=[max(q.mx(r['T'][a]-tr[a]*r['mi'],r['mi']),q.mx(-(r['T'][a]-tr[a]*r['mi']),r['mi']))/(w0*x[a]/o.xi[n]) for a in inn]; e=np.log(np.r_[[max(p,1e-99) for p in pos]])
        print('  w0 %.2f | min m(x_i)>0 on K at all times: %s | wi(t)/w0:'%(w0,min(pos)>0),' '.join('%.1f:%.2g'%(o.t[j],v/w0) for j,v in list(zip(tj,W))[::3]),'| core at t0+H relative to its bound: max %.3f'%max(co))
        for fac in (0,1.,1.5,2.):
            w,loss,H=outer(o,w0,fac*wi); ok=w is not None
            print('     factor %.1f on wi: outer width at t0+H / w0 = %s (max during H %.2f) | rate bound at C >= %s'%(fac,'%.3f'%(w[o.mask[n]].max()/w0) if ok else 'unbounded',max(H)/w0,'%.2f'%(o.lam-loss/o.c.H) if ok else '-'),flush=True)
