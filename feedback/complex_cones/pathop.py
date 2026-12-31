"""Task 2c. (i) Solution 1 on one global polynomial grid (48 nodes): half-period map (label of C) along the real path and along t=t0+s+i*eta*sin^2(pi s/H); leading multipliers; same images of polynomials; intermediate norm of the propagator on all grid functions.
(ii) finite check of Lemma 2 (generators with kernel in a sector)."""
from bg import *; from scipy.linalg import expm
import loops, full
g3=np.sqrt(3)/6
def jac(o,h):
    th,G,B=(v[0] for v in o.fields(h[None])); I=np.eye(o.nx); Th=I-o.A; hx=o.D@h; q=o.I1@((2*th*o.xi)[:,None]*Th); lg=q-(o.AC*G)@q; dG=G[:,None]*lg; dB=o.A@dG
    return (B-o.x)[:,None]*o.D+(hx-th*o.xi)[:,None]*dB+(th*o.xi)[:,None]*dG+((G-B)*o.xi)[:,None]*Th
nx=40; o=full.S(9,1,nx,.6,X1=1.); H=loops.H; V=Ch.chebvander(2*o.x-1,loops.nx0-1).T; K=abs(loops.kf)<=43; at=lambda s:np.exp(1j*np.pi*s*loops.kf[K])@loops.cf[K]@V
def T(eta,n=300):
    M=np.eye(nx,dtype=complex); mx=0; pa=lambda s:s+1j*eta/H*np.sin(np.pi*s)**2; dp=lambda s:1+1j*eta/H*np.pi*np.sin(2*np.pi*s)
    for i in range(n):
        s=(i+np.array([.5-g3,.5+g3]))/n; a,b=(jac(o,at(pa(q)))*dp(q)*H for q in s); M=expm((a+b)/2/n+np.sqrt(3)/12/n/n*(b@a-a@b))@M; mx=max(mx,abs(M).sum(1).max())
    return M,mx
M0,m0=T(0.); ev=lambda M:(lambda w:w[np.argsort(-abs(w))])(np.linalg.eigvals(M[1:,1:]-M[:1,1:])); P=np.stack([o.x,o.x**2,np.cos(2*o.x)],1); c=lambda A:A-A[:1]
print('real path: multipliers',np.round(ev(M0)[:3],4),'rate %.4f, largest norm %.1e'%(np.log(abs(ev(M0)[0]))/H,m0))
for eta in (.02,.05,.08,.12): M,m=T(eta); print('eta %.2f: multipliers'%eta,np.round(ev(M)[:3],4),'images of x, x^2, cos 2x: relative difference to the real path %.1e; largest norm of the propagator on grid functions %.1e'%(abs(c(M@P)-c(M0@P)).max()/abs(c(M0@P)).max(),m),flush=True)
rng=np.random.default_rng(0); n=6; inC=lambda u:(np.real(u[:,None]*u.conj()[None]).min()>=-1e-12)
for al in (0,10,34,60):
    K=np.tril(np.exp(1j*np.radians(al)*rng.uniform(-1,1,(n,n))),-1); bad=0; tot=0; E=expm(.02*K); worst=0
    for _ in range(40000):
        u=np.exp(1j*np.pi/2*rng.integers(0,2,n))*10**rng.uniform(-4,0,n); y=E@u; tot+=1; a=np.angle(y*np.exp(-1j*np.pi/4)); s=np.degrees(a.max()-a.min()); worst=max(worst,s); bad+=s>90+1e-9
    print('(ii) kernel in a sector of half-angle %d deg, step 0.02: share of extreme data that leave the cone %.4f, largest opening of the image %.2f deg'%(al,bad/tot,worst))
