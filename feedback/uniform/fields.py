"""central fields. Each returns (c,P,dr) with about nn points per P0."""
from lyap import *
def grid(P,nn=200): n=2*int(round(nn*P/P0/2)); return np.arange(n)*P/n
def per_interp(c,P): n=len(c); return CubicSpline(np.arange(n+1)*P/n,np.r_[c,c[0]],bc_type='periodic')
def A(): return per_interp(thr(),P0)
def Bf():
    z=np.load(FB+'/second/sol/second_K48.npz'); K=int(z['K']); u=z['u']; return z,K,u
def twofreq(A_,b,p,q,nn=200): P=q*P0; U=grid(P,nn); return A_*(np.cos(2*np.pi*U/P0)+b*np.cos(2*np.pi*p*U/P+.7)),P,0.
def slow(A_,f,nn=200): P=f*P0; U=grid(P,nn); return A_*np.cos(2*np.pi*U/P),P,0.
def tri(k,P,wd=.6,nn=200):
    """triangle wave of slope +-k, corners smoothed over wd (derivative = tanh profile)"""
    U=grid(P,nn); s=np.tanh(np.sin(2*np.pi*U/P)*P/(2*np.pi)/wd); s-=s.mean(); F=np.fft.rfft(k*s); w=2j*np.pi*np.arange(len(F))/P; w[0]=1; G=F/w; G[0]=0; return np.fft.irfft(G,len(U)),P,0.
def modthr(eps,m,nn=200): P=m*P0; U=grid(P,nn); return A()(U%P0)*(1+eps*np.cos(2*np.pi*U/P)),P,0.
_z={}
def Bs():
    """second solution: central field as a function of U (proper time), from the coefficients (time t=-log r_C): du=-2 N(t) r_C dt"""
    if not _z:
        z=np.load(FB+'/second/sol/second_K48.npz'); K=int(z['K']); u=z['u']; H=float(u[-1]); n=4096; ta=np.arange(2*n)/n; w=np.pi*np.arange(1,2*K,2); v=2*np.pi*np.arange(K)
        ph=np.c_[np.cos(np.outer(ta,w)),np.sin(np.outer(ta,w))]@u[:2*K]; N=np.c_[np.cos(np.outer(ta,v)),np.sin(np.outer(ta,v[1:]))]@u[2*K:4*K-1]; t=ta*H; P=2*H; f=2*N*np.exp(-t); fs=CubicSpline(np.r_[t,P],np.r_[f,2*N[0]*np.exp(-P)]); I=fs.antiderivative(); tot=I(P)/(1-np.exp(-P)); U=-np.log(tot-I(t)); phs=ph
        g=np.arange(-1,2); s=CubicSpline(np.concatenate([U+k*P for k in g]),np.tile(phs,3)); U0=U[0]; _z.update(P=P,f=lambda x:s(U0+(np.asarray(x)-U0)%P))
    return _z['f'],_z['P']
def zero(f,P):
    """an upward zero of f"""
    x=np.linspace(0,P,20001); y=f(x); i=np.where((y[:-1]<0)&(y[1:]>=0))[0]; i=i[np.argmax([y[min(j+300,20000)] for j in i])]; return x[i]
def word(w,wd=.25,nn=200):
    """concatenate whole periods of the two solutions ('a' = P 3.445, 'b' = P 7.696), joined at upward zeros, cross-fade width wd"""
    fa,(fb,Pb)=A(),Bs(); D={'a':(fa,P0,zero(lambda x:fa(x%P0),P0)),'b':(fb,Pb,zero(fb,Pb))}; T=np.r_[0,np.cumsum([D[q][1] for q in w])]; P=T[-1]; U=grid(P,nn); c=np.zeros(len(U)); nrm=0*c
    for i,q in enumerate(w):
        f,p,z=D[q]
        for s in (-P,0,P):
            x=U-T[i]+s; k=.25*(1+np.tanh(x/wd))*(1+np.tanh((p-x)/wd)); c+=k*f((z+x)%p); nrm+=k
    return c/nrm,P,0.
def rnd(seed,A_,P,nn=200):
    """smooth random field: modes |freq|<=3 per P0 on the circle of length P, amplitude normalized to half range A_"""
    U=grid(P,nn); r=np.random.default_rng(seed); K=int(3*P/P0); k=np.arange(1,K+1); a=r.normal(size=(2,K))*np.exp(-(k*P0/P)**2/2); c=np.cos(2*np.pi*np.outer(U,k)/P)@a[0]+np.sin(2*np.pi*np.outer(U,k)/P)@a[1]; return c*A_/((c.max()-c.min())/2),P,0.
def window(seed,A_,n,nn=200):
    """one fixed non-periodic field (random field of period 16 P0), window [0,n P0] closed up by a cross-fade of width .5"""
    c,PL,_=rnd(seed,A_,16*P0); f=per_interp(c,PL); P=n*P0; U=grid(P,nn); s=.5*(1+np.tanh((U-(P-1.2))/.3)); return f(U)*(1-s)+f((U-P)%PL)*s,P,0.
