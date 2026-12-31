"""Null geodesics with angular momentum L inside the past cone C, in similarity variables: x=r/r_C, q=-p_r r_C/L, t=-log r_C:
 x' = x-B+G/(x q)^2 ,  q' = q(B_x-1)+(G/x^2)_x/q   (area preserving).  Metric: -G B du^2-2G du dr+r^2 dOmega^2, du=2 r_C dt.
Trapped geodesics = bounded orbits. For a periodic orbit with half-period multiplier exp(+-Lam H) the l->infinity limit of the wave rates is 1-Lam(1/2+n) (wave action: A^2 e^{-2t} dx is conserved).
args: solution numbers"""
from near import *
from scipy.interpolate import RectBivariateSpline
class Geo:
    def __init__(s,n,M=200):
        o=Op(n,M); s.H=o.H; nt=256; T=np.arange(-8,nt+9)/nt; X=np.linspace(0,1,601); G=[];Bv=[];Gx=[];Bx=[]
        for t in T[8:8+nt]:
            q=o.at(t); xx=np.r_[q['x'][::-1]]; xx=np.append(0,xx) if xx[0]>0 else xx
            g=np.append((o.Vi@q['G'])@(np.ones(M)),q['G'][::-1][:]) if False else None
            c=[o.Vi@q[k] for k in ('x','G','B')]; dG=o.Vi@(q['D']@q['G']); dB=o.Vi@(q['D']@q['B']); sg=np.zeros_like(X); lo=np.zeros_like(X); hi=np.ones_like(X)
            for _ in range(45): mid=(lo+hi)/2; v=Ch.chebval(2*mid-1,c[0]); lo=np.where(v>X,mid,lo); hi=np.where(v>X,hi,mid)
            y=lo+hi-1; G.append(Ch.chebval(y,c[1])); Bv.append(Ch.chebval(y,c[2])); Gx.append(Ch.chebval(y,dG)); Bx.append(Ch.chebval(y,dB))
        pad=lambda a:np.r_[a[-8:],a,a[:9]]; s.f=[RectBivariateSpline(T,X,pad(np.array(a)),kx=3,ky=3) for a in (G,Bv,Gx,Bx)]; s.t2=None
        s.W=o.b['W']; k=np.fft.fftfreq(len(s.W),1/len(s.W)); s.Wc=(k,np.fft.fft(s.W)/len(s.W))
    def rhs(s,tau,x,q):
        w=np.real(np.exp(2j*np.pi*s.Wc[0]*tau)@s.Wc[1])*s.H; X=np.clip(x,1e-6,1); G,B,Gx,Bx=[f.ev(np.full(X.shape,tau%1),X) for f in s.f]; return w*(x-B+G/(x*q)**2),w*(q*(Bx-1)+(Gx/X**2-2*G/X**3)/q)
    def map(s,x,q,n=400,half=1,keep=False):
        x,q=[np.array(a,float) for a in (x,q)]; d=1/n; K=[]; dead=np.zeros(x.shape,bool)
        with np.errstate(all='ignore'):
            for i in range(n*half):
                t=i*d; a=s.rhs(t,x,q);b=s.rhs(t+d/2,x+d/2*a[0],q+d/2*a[1]);c=s.rhs(t+d/2,x+d/2*b[0],q+d/2*b[1]);e=s.rhs(t+d,x+d*c[0],q+d*c[1]); x=x+d/6*(a[0]+2*b[0]+2*c[0]+e[0]); q=q+d/6*(a[1]+2*b[1]+2*c[1]+e[1])
                dead|=~((x>1e-3)&(x<1)&(q>0)&(q<1e6)); x=np.where(dead,np.nan,x); q=np.where(dead,np.nan,q)
                if keep: K.append((t+d,x.copy(),q.copy()))
        return (x,q,K) if keep else (x,q)
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        g=Geo(n); a,b=np.meshgrid(np.linspace(.02,.99,120),np.exp(np.linspace(np.log(.05),np.log(300),160))); a,b=a.ravel(),b.ravel(); x1,q1=g.map(a,b,n=300); ok=np.isfinite(x1); print('solution',n,'half period H %.4f'%g.H,'starts that stay inside for one half period: %d of %d'%(ok.sum(),ok.size),flush=True)
        r=np.hypot(x1-a,np.log(q1/b)); r[~ok]=9; found=[]
        for j in np.argsort(r)[:60]:
            z=np.array([a[j],np.log(b[j])]); good=False
            for it in range(40):
                e=1e-6; P=np.array([z,z+[e,0],z+[0,e]]).T; X,Q=g.map(P[0],np.exp(P[1]),n=600); 
                if not np.isfinite(X).all(): break
                F=np.array([X,np.log(Q)]); J=(F[:,1:]-F[:,:1])/e; d=np.linalg.solve(J-np.eye(2),z-F[:,0]); z=z+d*min(1,.2/np.linalg.norm(d))
                if np.linalg.norm(d)<1e-10: good=True; break
            if good and not any(np.linalg.norm(z-y)<1e-5 for y in found):
                found.append(z); m=np.linalg.eigvals(J); L=np.log(abs(m).max())/g.H; X,Q,K=g.map(z[:1],np.exp(z[1:]),n=600,keep=True); xs=[k[1][0] for k in K]
                print('  periodic trapped null geodesic: x0 %.6f q0 %.6f multipliers %s det %.6f Lam %.5f  x range %.3f..%.3f  => rate for l->inf: %.4f, next %.4f'%(z[0],np.exp(z[1]),np.round(m,5),np.linalg.det(J),L,min(xs),max(xs),1-L/2,1-1.5*L),flush=True)
        if not found: print('  no period-1 orbit found; smallest return distance %.3g'%r.min())
