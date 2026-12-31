"""Trapping criteria on one stored spherical run of ref_copy (Ric = 2 dphi dphi, metric -Om^2 du dv + r^2, u = cone, v = ray, Om^2 = -4 r_u k).
Slices ds^2 = Om^2 |du| dv.  mu-|J| = 4 min(phi_v dv/ds, phi_u du/ds)^2.  Criterion value >= 1 means: hypothesis holds."""
import numpy as np,numba as nb,os
from math import gcd
from ref_copy import go,clus,lin
O=dict(cache=True,error_model='numpy')
SY=np.pi*np.sqrt(1.5)                                   # Schoen-Yau: Rad*sqrt(Lambda) >= SY
MV=np.array([(a,b) for a in range(1,13) for b in range(1,13) if gcd(a,b)==1])
def run(v,vp,h,trap=False,jump=.7,st=2):
    """fields on the square grid (every st-th cone and ray), derivatives per coarse index"""
    A,E,C,T,last,n=go(v,vp,h,store=2,trap=trap,jump=jump);s=st//2
    Hh=last//2+1;Q=A[:Hh:s,:,0,::st];nact=C[:Hh:s,7];r=Q[:,1];H,N=r.shape;I,J=np.indices((H,N))
    act=(J>=I)&(J*st<nact[:,None])
    l=(Q[:,0]+vp[None,::st])*st;nu=Q[:,2]*st;k=Q[:,4]*st;m=Q[:,3]
    with np.errstate(all='ignore'): pv=Q[:,5]/r*st;pu=Q[:,6]/r*st;mu=2*m/r
    d=np.arange(H);pc=C[:Hh:s,9]*st;pv[d,d]=pc;pu[d,d]=pc;mu[d,d]=0
    F=dict(r=r.copy(),l=l,nu=nu,k=k,m=m,pv=pv,pu=pu,mu=mu,act=act,C=C,last=last,H=H,N=N,om=np.sqrt(np.maximum(-4*nu*k,0)),v=v[::st])
    t=act&(l<=0);F['trap']=t;F['iT']=int(np.argmax(t.any(1))) if t.any() else H   # first cone with r_v<=0
    F['jT']=int(np.argmax(t[F['iT']])) if t.any() else -1
    F['reg']=act&(np.cumsum(t,1)==0)&(np.cumsum(t,0)==0)                         # no trapped sphere between it and the center on its cone, nor earlier on its ray
    return F
@nb.njit(**O)
def dp(om,pv,pu,ok,sl,mv,free):
    """longest spherical spacelike slice from the center (free=0) or from any sphere (free=1) that ends at (i,j) and has mu-|J|>=sl^2 at the ends of every segment"""
    H,N=om.shape;L=np.full((H,N),-1.)
    for i in range(H-1,-1,-1):
        for j in range(i,N):
            if not ok[i,j]: continue
            b=0. if (free or i==j) else -1.
            for q in range(mv.shape[0]):
                a=i+mv[q,0];c=j-mv[q,1]
                if a>=H or c<a or not ok[a,c] or L[a,c]<0: continue
                g=np.sqrt(mv[q,0]*mv[q,1]);d=g*(om[i,j]+om[a,c])/2
                if sl>0:
                    e=2*mv[q,1];f=2*mv[q,0]
                    if sl*g*om[i,j]>min(e*abs(pv[i,j]),f*abs(pu[i,j])) or sl*g*om[a,c]>min(e*abs(pv[a,c]),f*abs(pu[a,c])): continue
                if L[a,c]+d>b: b=L[a,c]+d
            L[i,j]=b
    return L
def schoen_yau(F,ok,nl=36):
    """upper bounds over ALL spherical slices inside ok, with Rad <= proper radius (balls) and Rad <= width/2 (shells): (SY balls, SY shells, Yau 2001 with boundary term)"""
    q=4*abs(F['pv']*F['pu'])/np.maximum(F['om'],1e-300)**2;q=np.where(ok&(F['r']>0),q,0);top=np.sqrt(np.nanmax(q));a=s=y=0.;arg=None
    B=np.where(ok&(F['r']>0),8/3*np.maximum(1-F['mu'],0)/np.maximum(F['r'],1e-300)**2,0)
    for sl in np.r_[0,top*np.logspace(-4,0,nl)]:
        L=dp(F['om'],F['pv'],F['pu'],ok,sl,MV,0);w=sl*L.max()/SY
        if w>a: a=w;arg=np.unravel_index(L.argmax(),L.shape)+(sl,)
        y=max(y,np.nanmax(np.sqrt(sl*sl+B)*np.maximum(L,0))/SY)
        if sl>0: s=max(s,sl*dp(F['om'],F['pv'],F['pu'],ok,sl,MV,1).max()/2/SY)
    return a,s,y,arg
@nb.njit(**O)
def cone(r,m,pv,l,i,n):
    """on one cone, sup over pairs of spheres: 0 An-Tan/Christodoulou ratio eta/(d/(1+d)(2+log 1/d)), 1 its d, 2 largest b in the An-Luk type condition mean(2 th^2) >= 4 b sup sqrt2|th|, 3 its d, 4 sup eta for d<=.1, 5 sup eta for d<=.5"""
    o=np.zeros(6)
    for a in range(i+1,n-1):
        S=0.;T=0.
        for c in range(a+1,n):
            d=r[c]/r[a]-1
            if d>=1: break
            if d<=0 or l[c]<=0: break
            e=2*(m[c]-m[a])/r[c];R=e/(d/(1+d)*(2+np.log(1/d)))
            if R>o[0]: o[0]=R;o[1]=d
            x=pv[c]*r[c]/l[c];y=pv[c-1]*r[c-1]/l[c-1];T+=(r[c]-r[c-1])*(x*x+y*y);S=max(S,np.sqrt(2.)*max(abs(x),abs(y)))   # T = int 2 th^2 dr
            if S>0 and c>=a+2:
                b=T/(r[c]-r[a])/(4*S)
                if b>o[2]: o[2]=b;o[3]=d
            if d<=.1 and e>o[4]: o[4]=e
            if d<=.5 and e>o[5]: o[5]=e
    return o
def cones(F,upto):
    return np.array([cone(F['r'][i],F['m'][i],F['pv'][i],F['l'][i],i,int(F['act'][i].sum())+i) for i in range(upto)])
@nb.njit(**O)
def bil(f,x,y):
    i=int(x);j=int(y);s=x-i;t=y-j
    if j==i:                                                 # cell cut by the diagonal: linear on the triangle (i,j),(i,j+1),(i+1,j+1)
        return f[i,j]*(1-t)+(t-s)*f[i,j+1]+s*f[i+1,j+1]
    return (1-s)*((1-t)*f[i,j]+t*f[i,j+1])+s*((1-t)*f[i+1,j]+t*f[i+1,j+1])
@nb.njit(**O)
def slice_(i0,al,r,l,nu,om,pv,mu,wu,wv,ok,h):
    """slice K_L+al K_R=0 from the center at cone i0: d chi/ds = -n(log Om) - al n(r)/r, a=e^chi/Om, b=e^-chi/Om, s=a dv-b du.
    returns sup of (M-P)/l and of Khuri's ratio over spheres on it, r and i,j there, and whether a sphere with r_v<=0 was met"""
    H,N=r.shape;x=float(i0);y=float(i0);chi=0.;L=0.;MP=0.;V=0.;mn=1e300;o=np.zeros(9);o[8]=-1
    f0=0.;fo=0.
    def_=0
    for st in range(200000):
        if not (x>=1 and y<N-2 and x<H-1 and y>=x): break
        i=int(x);j=int(y)
        if not(ok[i,j] and ok[i,j+1] and ok[i+1,j+1]): break
        O_=bil(om,x,y);ds=h*O_;xs=x;ys=y;cs=chi;gx=gy=gc=0.
        for q in range(2):                                   # Heun
            Om=bil(om,xs,ys);a=np.exp(cs)/Om;b=np.exp(-cs)/Om;R=bil(r,xs,ys);nr=a*bil(l,xs,ys)+b*bil(nu,xs,ys)
            kc=-(a*bil(wv,xs,ys)+b*bil(wu,xs,ys))-(al*nr/R if ys-xs>1.5 else 0.)
            gx+=-b/2;gy+=a/2;gc+=kc/2
            if q==0: xs=x-b*ds;ys=y+a*ds;cs=chi+kc*ds
            if not (xs>=0 and ys<N-2 and ys>=xs and xs<H-1): return o          # also stops nan
        ep=2*np.exp(chi)/O_*bil(pv,x,y);R=bil(r,x,y);fn=.5*ep*ep*R*R
        x+=ds*gx;y+=ds*gy;chi+=ds*gc;L+=ds;MP+=ds*(fn if st==0 else (fn+fo)/2);fo=fn;V+=4*np.pi*ds*R*R;mn=min(mn,ep*ep/(8*np.pi))
        if not (x>=1 and y<N-2 and x<H-1): break
        if y-x<4 or V<=0: continue
        ml=bil(l,x,y);R=bil(r,x,y);mm=bil(mu,x,y)
        if MP/L>o[0]: o[0]=MP/L;o[1]=R;o[2]=x;o[3]=y
        z=(mn+3/(32*np.pi)*4*(1-mm)/R**2)/(1.5*L/V)
        if z>o[4]: o[4]=z;o[5]=R;o[6]=x;o[7]=y
        if ml<=0: o[8]=x;break
    return o
def slices(F,al,step=4,h=.25):
    lo=np.log(np.maximum(F['om'],1e-300));H,N=lo.shape;a=F['act'];wv=np.zeros_like(lo);wu=np.zeros_like(lo)
    wv[:,1:-1]=(lo[:,2:]-lo[:,:-2])/2;wu[1:-1]=(lo[2:]-lo[:-2])/2
    for i in range(H):
        if i<N-2: wv[i,i]=-1.5*lo[i,i]+2*lo[i,i+1]-.5*lo[i,i+2]
        if i>1: wu[i,i]=1.5*lo[i,i]-2*lo[i-1,i]+.5*lo[i-2,i];wu[i-1,i]=(lo[i,i]-lo[i-2,i])/2
    return [(i,)+tuple(slice_(i,al,F['r'],F['l'],F['nu'],F['om'],F['pv'],F['mu'],wu,wv,a,h)) for i in range(3,H-2,step)]
if __name__=='__main__':                                     # checks: flat space
    v,vp=lin(1.,401);F=run(v,vp,1e-6*np.cos(3*v)*v);ok=F['act'];L=dp(F['om'],F['pv'],F['pu'],ok,0.,MV,0)
    print('flat: longest slice / r at (0.25,1) cone,ray',L[50,200]/F['r'][50,200],'(1 exact)')
    s=slices(F,2.,20);print('maximal slice: r/l at end should be 1; M-P over l tiny',s[3][1:5])
    g=lambda t:1.;print('SY const',SY)
