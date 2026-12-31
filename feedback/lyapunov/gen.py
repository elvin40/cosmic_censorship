"""Orbits of the rescaled flow on the past cone C of the first singular point, evolved with ../refcode/ref.py. State = profiles of mu, theta, zeta in x=r/r_C.
gen.py FAMILY n0 n1 -> orb/FAMILY_k.npz: t=-log r_C, F (features, see feats), sup-norm data. One file per orbit (resume = skip existing)."""
import sys,os,itertools; sys.path.insert(0,'../refcode')
import numpy as np,ent
src=open('../refcode/ref.py').read().replace('A[h,3,m,j]=W[4,m,j]','A[h,3,m,j]=X[m,j]')   # row 3 = (r phi)_x instead of m
assert 'A[h,3,m,j]=X[m,j]' in src
if not os.path.exists('refx.py') or open('refx.py').read()!=src: open('refx.py','w').write(src)
from refx import go,Klog,cum
def grid(R,N,cs):
    """rays with density const + sum w/sqrt((v-c)^2+eps^2)"""
    S=lambda v:.2*v/R+sum(w*(np.arcsinh((v-c)/e)+np.arcsinh(c/e))/(np.arcsinh((R-c)/e)+np.arcsinh(c/e)) for c,e,w in cs); T=S(R); y=np.linspace(0,T,N); lo=np.zeros(N); hi=np.full(N,float(R))
    for _ in range(110): m=(lo+hi)/2; q=S(m)<y; lo=np.where(q,m,lo); hi=np.where(q,hi,m)
    v=hi; v[0]=0; v[-1]=R; d=.2/R+sum(w/(np.arcsinh((R-c)/e)+np.arcsinh(c/e))/np.sqrt((v-c)**2+e*e) for c,e,w in cs); return v,T/d/(N-1)
IJK=[(i,j,k) for i in range(4) for j in range(7) for k in range(7) if 0<2*i+j+k<=6 and (j+k)%2==0]
PQ=[(p,q) for p in (0,1,2,4) for q in (0,1,2)]
NAMES=['int mu^%d th^%d ze^%d x^%d (1-x)^%d dx/x'%(*a,*b) for a in IJK for b in PQ]+['C: mu^%d th^%d ze^%d'%a for a in IJK]+['log(1-mu_C)','int a dx/x','(h_x(0))^2','(h_x(0))^4','int th^2(1+a) dx/x']
def feats(mu,th,ze,x,integ,slope):
    P=[np.ones_like(x)]
    w={b:x**b[0]*(1-x)**b[1] for b in PQ}; o=[]; c=[]
    for i,j,k in IJK:
        f=mu**i*th**j*ze**k; o+=[integ(f*w[b]) for b in PQ]; c.append(f[-1])
    a=mu/(1-mu); s=slope**2; return np.array(o+c+[np.log(1-mu[-1]),integ(a),s,s*s,integ(th*th*(1+a))])
def cones(A,j,last,dt=.1,nmin=60):
    """series on ray j as C. returns t,F,profiles on fixed x grid"""
    rC=A[:,1,0,j]; H=min(last//2,(j-nmin)//2); t=-np.log(rC[:H+1]); pick=[0]
    for h in range(1,H+1):
        if t[h]-t[pick[-1]]>=dt: pick.append(h)
    X=np.r_[np.geomspace(1e-5,.5,60),1-np.geomspace(.5,1e-7,80)[1:],1.]; T=[];F=[];Pf=[];chk=[];Q=[]
    for h in pick:
        i=2*h; l,r,ru,xx,k=A[h,:,0,i:j+1]; l=l+R0[i:j+1]; n=len(l)
        c=lambda f,van=1:(lambda o:(cum(f[None],o,0,n,van),o[0])[1])(np.zeros((1,n)))
        ps=c(xx); hh=xx/l; ph=np.r_[hh[0],ps[1:]/r[1:]]; th=hh-ph; th[0]=0; lr=np.r_[0,l[1:]/r[1:]]     # d log r = lr dj
        mu=1-l/k; mu[0]=0; nu=abs(ru); ze=-c(nu*th*lr)/nu; x=r/r[-1]; sl=np.polyfit(x[1:7],hh[1:7],2)[1]
        T.append(t[h]);Q.append(ent.dens(np.interp(ent.x,x,mu),np.interp(ent.x,x,th)));F.append(feats(mu,th,ze,x,lambda f:c(f*lr)[-1],sl)); Pf.append(np.interp(X,x,th)); chk.append((mu[-1]/(1-mu[-1]),th[-1],ze[-1]))
    return np.array(T),np.array(F),np.array(Pf),np.array(chk),ent.series(np.array(T),Q)
R0=None
def orbit(f,R,N,cs,V=None,span=9,dt=.1,verb=False):
    """find first singular ray V by repeated clustering, then sample"""
    global R0
    w=1e-2 if V else .3
    if V is None:
        v,vp=grid(R,1201,cs or [(R/2,R/2,.8)]); A,E,C,T,last,n=go(v,vp,f(v)); 
        if last>=1200: return None
        lo,hi=v[max(last-2,0)],v[min(n+1,1200)]
    else: lo,hi=V*(1-w),min(R,V*(1+w))
    for it in range(14):
        V=(lo+hi)/2; e=max((hi-lo)/4,1e-11*V); v,vp=grid(min(R,3*V),1201,[(V,e,.8)]+list(cs)); A,E,C,T,last,n=go(v,vp,f(v))
        if last>=1200: hi=min(R,hi+3*(hi-lo)); continue
        a,b=v[max(last-3,0)],v[min(n+2,1200)]; lo,hi=(a,b) if b-a<.9*(hi-lo) else (lo,hi)
        if verb: print(it,lo,hi,last,n)
        if hi-lo<1e-10*V or b-a>=.9*(hi-lo) and it>8: break
    V=(lo+hi)/2; v,vp=grid(min(R,3*V),N,[(V,max(3*(hi-lo),1e-10*V),.8)]+list(cs)); R0=vp; A,E,C,T,last,n=go(v,vp,f(v),store=2); j=int(np.searchsorted(v,lo))-1
    j=min(j,n-1); t,F,P,c,G=cones(A,j,last,dt); return dict(G=G,t=t,F=F,P=P,c=c,V=V,w=(hi-lo)/V,err=float(np.nanmax(C[:max(1,(j-60)//2),3])))
