"""Kasner exponents p, slice t=1 (flat), sphere S = r(th) (surface of revolution about x1, needs p2=p3).
Collapse is t->0. Checks (2.1),(2.2),(2.3) of EXTERIOR.md on arbitrary spheres, then solves for the marginal sphere outside N."""
import numpy as np
from scipy.optimize import fsolve
p=np.array([-1,2,2])/3
def grid(n):
    x,w=np.polynomial.legendre.leggauss(n); return np.arccos(x)[::-1],w[::-1]
def geo(c,n):
    """r=sum c_k cos(2k th): exact derivatives"""
    th,w=grid(n); k=2*np.arange(len(c))
    r=np.cos(np.outer(th,k))@c; r1=-np.sin(np.outer(th,k))@(c*k); r2=-np.cos(np.outer(th,k))@(c*k*k)
    s,co=np.sin(th),np.cos(th)
    X=r*co; R=r*s; X1=r1*co-r*s; R1=r1*s+r*co; X2=r2*co-2*r1*s-r*co; R2=r2*s+2*r1*co-r*s
    v=np.hypot(X1,R1); nx,nr=R1/v,-X1/v      # outer normal
    tx,tr=X1/v,R1/v
    kt=(X2*nx+R2*nr)/v**2*-1; kf=nr/R        # principal curvatures
    dA=2*np.pi*R*v*w/s
    return dict(th=th,X=X,R=R,nx=nx,nr=nr,tx=tx,tr=tr,kt=kt,kf=kf,dA=dA,v=v)
def fields(c,n):
    g=geo(c,n); a,b=p[0],p[1]
    pnn=a*g['nx']**2+b*g['nr']**2; ptt=a*g['tx']**2+b*g['tr']**2; ptn=a*g['tx']*g['nx']+b*g['tr']*g['nr']
    bx,br=(1-a)*g['X'],(1-b)*g['R']
    bn=bx*g['nx']+br*g['nr']; Y=bx*g['tx']+br*g['tr']          # K = -T'+bn nu+Y
    gam,alp=(bn+1)/2,(bn-1)/2
    # d(gam)/dl along the profile: d(beta.nu)=dbeta.nu+beta.(kt t)
    dbn=(1-a)*g['tx']*g['nx']+(1-b)*g['tr']*g['nr']+Y*g['kt']
    zeta=ptn+dbn/2/gam
    chi_t,chi_f=g['kt']-ptt,g['kf']-b; thL=(chi_t+chi_f)/gam; sh=(chi_t-chi_f)**2/2/gam**2
    thLb=(-(g['kt']+g['kf'])-(ptt+b))*gam
    A=alp*gam; F=2*(a*(1-a)*g['X']*g['nx']+b*(1-b)*g['R']*g['nr'])
    q=1+F/2-zeta*Y
    return g,dict(a=A,zeta=zeta,Y=Y,th=thL,thb=thLb,sh=sh,q=q,F=F,bn=bn,H=g['kt']+g['kf'],pnn=pnn)
def test(c,n):
    g,f=fields(np.array(c,float),n); I=lambda z:(z*g['dA']).sum()
    print('c',c,'n',n,'min a %.4f max a %.4f'%(f['a'].min(),f['a'].max()))
    print('  charge  int F/2 = %.2e ; area law %.2e'%(I(f['F']/2),I(f['a']*f['th']-f['thb'])-2*I(1)))
    print('  identity: lhs %.10f rhs %.10f'%(I(f['q']*f['th']),8*np.pi-2*I(f['zeta']**2)+I(f['a']*(f['th']**2/2-f['sh']))))
def mots(n,m,g0=None):
    c0=np.zeros(m); c0[0]=4. if g0 is None else 0
    if g0 is not None: c0[:len(g0)]=g0
    th=None
    def res(c):
        g,f=fields(c,2*m); return (f['H']-(1-f['pnn']))[:m]      # north half, symmetric
    c,info,ok,msg=fsolve(res,c0,full_output=True,xtol=1e-13); return c,ok,np.abs(info['fvec']).max()
if __name__=='__main__':
    test([3],40); test([3,.4,-.1],40); test([5,1,.3],60); test([2.5,-.8],60); test([2.5,-.8],90)
    g0=[4.,0]
    best=None
    for start in ([4.,0],[5.,-1],[3.5,-1.2],[2.6,-1.2],[2.2,-1,.2]):
        c,ok,r=mots(0,10,np.array(start)); print('start',start,ok,r,c[:4])
        if ok==1 and best is None: best=c
    if best is not None:
        for m in (14,20,28):
            best,ok,r=mots(0,m,best); g,f=fields(best,200); I=lambda z:(z*g['dA']).sum()
            print('m',m,ok,r,'x1 pole',best.sum(),'equator',(best*(-1.)**np.arange(m)).sum(),'min a',f['a'].min(),'max|th|',abs(f['th']).max(),
              '\n   torsion part int zeta^2/4pi',I(f['zeta']**2)/4/np.pi,' shear part int a|chi|^2/8pi',I(f['a']*f['sh'])/8/np.pi,'max thb',f['thb'].max())
