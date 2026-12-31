"""Item 5: mass of the first marginally trapped cone at the outer ray for L8 when the inner core has formed its own horizon first.
Stage 1: red.py up to 1-mu=1e-6 (inner horizon). Stage 2: exterior v>=v_b in double null variables r, lam=r_v, chi=lam/(1-mu), nu=-r_u, z=r phi_u. The ray v_b sits at r_b=x_b*r_h, mass frozen (no flux through v_b, z=0 there), gauge nu_b=1-mu_b (static time).
nu_v=nu chi mu/r, z_v=nu phi_v, lam_u=-nu chi mu/r, chi_u=-chi z^2/(r nu), phi_u=z/r, r_u=-nu, mu=1-lam/chi. lam=e^x may be 1e-40: representable. Stop when lam<=0 somewhere (mu=1)."""
import sys,numpy as np,numba as nb
sys.path.insert(0,'../redshift');sys.path.insert(0,'../scan')
import red,lines,json
from red import *
@nb.njit
def rhs(r,l,c,p,v,f,dr,dl,dc,dp):
    N=len(v);nu=f;z=0.;dr[0]=-nu;dp[0]=0.;mb=0.
    m=1-l[0]/c[0];dl[0]=-nu*c[0]*m/r[0];dc[0]=0.;a0=c[0]*m/r[0]
    for j in range(1,N):
        m=1-l[j]/c[j];a=c[j]*m/r[j];d=v[j]-v[j-1];n2=nu*np.exp(d*(a+a0)/2);z+=(nu+n2)/2*(p[j]-p[j-1]);nu=n2;a0=a
        dr[j]=-nu;dl[j]=-nu*a;dc[j]=-c[j]*z*z/(r[j]*nu);dp[j]=z/r[j]
    return nu
@nb.njit
def go(r,l,c,p,v,acc):
    N=len(v);rb=r[0];mb=rb*(1-l[0]/c[0])/2;x=np.log(l[0]/c[0]);A=[np.zeros(N) for _ in range(8)];u=0.
    for it in range(400000):
        f=np.exp(x);rhs(r,l,c,p,v,f,A[0],A[1],A[2],A[3]);q=0.
        for j in range(N):
            q=max(q,abs(A[1][j]/l[j]) if l[j]>1e-3*c[j] else 0.);q=max(q,abs(A[0][j])/r[j])
        k=mb*2/(r[0]*r[0]);q=max(q,k);du=acc/q
        r2=r+du*A[0];l2=np.maximum(l+du*A[1],l*1e-3);c2=c+du*A[2];p2=p+du*A[3];x2=x-du*k
        l2[0]=np.exp(x2)*c2[0]
        rhs(r2,l2,c2,p2,v,np.exp(x2),A[4],A[5],A[6],A[7])
        # lam by its log derivative: keeps lam>0 away from trapping
        ln=l*np.exp(du*(A[1]/l+A[5]/l2)/2)
        r=r+du*(A[0]+A[4])/2;c=c+du*(A[2]+A[6])/2;p=p+du*(A[3]+A[7])/2;x-=du*(k+2*mb/(r2[0]*r2[0]))/2;l=ln;l[0]=np.exp(x)*c[0];u+=du
        # outer region: ratio 1-mu at rays with r>1.5 r_b
        mm=1.;im=0
        for j in range(N):
            if r[j]>1.5*2*mb and l[j]/c[j]<mm: mm=l[j]/c[j];im=j
        if mm<1e-4: return u,r[im],mm,v[im],it,l[-1]/c[-1],r[-1]
        if r[-1]<1.5*2*mb: return u,-1.,mm,v[-1],it,l[-1]/c[-1],r[-1]
    return u,-2.,mm,v[im],it,l[-1]/c[-1],r[-1]
if __name__=='__main__':
    R,f=lines.L['L8'];sc=json.load(open('../scan/changes.json'))['L8']['changes'][0][1]
    for x in (1.10,1.12,1.13,1.15,1.21):
        for N,xb,acc in ((1600,1.1,.02),(3200,1.1,.02),(3200,1.3,.01)):
            r0=grid(R,N);h=x*sc*f(r0);a=q(r0,h,1-1e-6);us=a[3]
            b=red.run(r0,h,np.array([a[5][a[1]-1]*1.0+0]),red.J0,1-1e-6) # placeholder time: last arrival
            # state close to the stop: use the last snapshot time before the stop
            t=np.linspace(.9,1.,400)*np.nanmax(a[5]);ts=np.r_[t,np.nanmax(a[5])+np.linspace(0,.2,200)[1:]];A=red.run(r0,h,ts,red.J0,1-1e-6)[7];k=max(i for i in range(len(ts)) if np.isfinite(A[i,0]).any())
            o=np.isfinite(A[k,0]);rr,g,gb,K,hh=[A[k,i][o] for i in range(5)];v=r0[o];mu=1-gb/g;ih=int(np.argmax(np.where(rr<.5,mu,0)));rh=rr[ih]*mu[ih]
            j=np.searchsorted(rr,xb*rh);P=np.r_[hh[0]*rr[0],hh[0]*rr[0]+np.cumsum((hh[1:]+hh[:-1])/2*np.diff(rr))]/rr;lam=np.exp(-K)
            print('s/s* %.2f N %d xb %.1f: stage 1 max mu(inner) %.6f r %.4f m %.4f | m at v_b %.4f, m at outer ray %.4f |'%(x,N,xb,mu[ih],rr[ih],rh/2,rr[j]*mu[j]/2,rr[-1]*mu[-1]/2),'outer mu=1: u %.2f r %.4f (m %.4f) 1-mu %.1e v %.3f steps %d'%((lambda e:(e[0],e[1],e[1]/2,e[2],e[3],e[4]))(go(rr[j:].copy(),lam[j:].copy(),(lam/(gb/g))[j:].copy(),P[j:].copy(),v[j:].copy(),acc))),flush=True)
