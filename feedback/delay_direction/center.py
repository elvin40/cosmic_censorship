"""Test set 3 (center line). Usage: center.py tag N   (N = nodes of the direct runs; the projection uses M=96)
Bump: dphi = a*[f((r-r0)/l)+f((r+r0)/l)], f Gaussian unless stated; dh=d(r dphi)/dr. C = coefficient of the growing perturbation, max|dmu| at the phase of peak mu, per unit a."""
import evo_local
from delay import *
from numpy.polynomial import legendre as Lg
N=int(sys.argv[3]) if len(sys.argv)>3 else 256; M=96
gau=(lambda s:np.exp(-s*s),lambda s:-2*s*np.exp(-s*s))
def cf(s): q=np.where(abs(s)<1,1-s*s,1.); return np.where(abs(s)<1,np.exp(1-1/q),0.)
def cd(s): q=np.where(abs(s)<1,1-s*s,1.); return np.where(abs(s)<1,np.exp(1-1/q)*(-2*s)/q**2,0.)
def bump(r,r0,l,f=gau): return sum(f[0]((r-s*r0)/l)+r/l*f[1]((r-s*r0)/l) for s in (1,-1))
_c={}
def functional(T):                                  # C = q(dh on nodes of [0,R]), normalized; also Legendre density for narrow bumps
    k=round(T,9)
    if k not in _c:
        C,h,R,u,Tb,w,V,W,ix=modes(T); v=V[:,ix[0]].real; wl=W[ix[0]].real; kk=int(np.ceil((Tb-T0)/HE+.05)); Tr=T0+kk*HE
        s=march(C,h,R,u,Tr,D=v[:,None],store=1,trim=False)[1][-1]; m1=obs(C.o,s[2],s[3])[0][:,0]; nv=m1[abs(m1).argmax()]*np.exp(-LAM*(Tr-Tb))
        o=C.o; deg=40; P=Lg.legvander(2*o.x-1,deg); co=(2*np.arange(deg+1)+1)*(wl*nv@P); _c[k]=(o,R,Tb,wl*nv,co)
    return _c[k]
def Cadj(T,r0,l,f=gau,quad=True):                   # r0,l in units of r_cone; quad: integrate the density (valid for any l)
    o,R,Tb,q,co=functional(T)
    if not quad: return q@bump(o.x*R,r0*R,l*R,f)
    a,b=max(0,r0-7*l),min(1,r0+7*l); x,wt=Lg.leggauss(600); y=a+(b-a)*(x+1)/2; return ((b-a)/2*wt*Lg.legval(2*y-1,co))@bump(y,r0,l,f) if b>a else 0.
def last(out,T1,rgrid,o):                           # state at u*-exp(-T1), cubic in u, on rgrid; returns h and D
    U=np.array([s[0] for s in out[-4:]]); ut=B.us-np.exp(-T1); L=[np.prod([(ut-U[j])/(U[i]-U[j]) for j in range(4) if j!=i]) for i in range(4)]
    return sum(c*o.ev(np.column_stack([s[2],s[3]]),rgrid/s[1]) for c,s in zip(L,out[-4:]))
def direct(T,bs,fac,k=1,n=N,f=gau,nl=None,lo=1.4,hi=3.4):  # linear runs for all bumps bs=[(r0,l)], projected after k half echoes
    C,h,R,u,Tb=state(B,S,T,n,fac); rc=R/fac; D=np.column_stack([bump(C.o.x*R,r0*rc,l*rc,f) for r0,l in bs])
    if nl is not None: h=h+nl*D[:,0]
    out=march(C,h,R,u,Tb+k*HE+2e-3,D=D,store=1 if k*HE<.1 else 1,trim=fac>1.2,lo=lo,hi=hi)[1]; o,R2,T2,q,_=functional(T+k*HE)
    out=[s for s in out if -np.log(B.us-s[0])<T2+1e-3]; X=last(out,T2,o.x*R2,C.o); return (q@X)[1:]*np.exp(-LAM*(T2-Tb)),out,rc,Tb
def slope(l,c): l,c=np.log(l),np.log(abs(np.array(c))); return np.polyfit(l,c,1)[0]
def par(l): return [(.3,x) for x in l]
if __name__=='__main__':
    T=T0+.375*HE; ls=np.array([.45,.3,.2,.15,.1,.07,.05,.035,.025,.0175,.0125])
    print('N',N,'## 3.1 width scaling, injection phase 0.375, r0/r_cone as stated, C per unit peak amplitude of dphi')
    print(' density check: functional on nodes against integrated density at l=0.1, r0=.3:',Cadj(T,.3,.1,quad=False),Cadj(T,.3,.1))
    for r0 in (.3,.4,.6):
        c1,out,rc,Tb=direct(T,[(r0,l) for l in ls],1.03); ca=np.array([Cadj(T,r0,l) for l in ls]); ta=arrive(int(np.argmin(abs(Ts-Tb))),r0*rc); pk=np.array([max(abs(s[3][0,i]) for s in out if abs(Tof(s)-ta)<3*l+.02) for i,l in enumerate(ls)]) if ta<Tb+HE-.1 else np.full(len(ls),np.nan)
        print(' r0 %.1f, arrival at center after dT=%.3f.  l: C direct, C from projection at injection, peak |dphi(center)|/a at arrival, peak*l/r0'%(r0,ta-Tb))
        for i,l in enumerate(ls): print('   %.4f  %.4e %.4e  %.2f %.3f'%(l,c1[i],ca[i],pk[i],pk[i]*l/r0))
        s=ls<=.071; fine=[.02,.01,.005,.002,.001]; cs=[Cadj(T,r0,l) for l in fine]; print('   exponent for l<=0.07: direct %.3f, projection %.3f; projection for l=.02...001: %.3f; center peak exponent %.3f'%(slope(ls[s],c1[s]),slope(ls[s],ca[s]),slope(fine,cs),slope(ls[s],pk[s])))
    print(' outside the cone (Gaussian tail inside the cone is the only contact); contact = exp(-((r0-1)/l)^2)')
    for r0 in (1.1,1.5,2.5):
        L=np.array([.4,.2,.1,.05,.035]); c1,_,_,_=direct(T,[(r0,l) for l in L],3.); print('  r0 %.1f '%r0,' '.join('l=%.3f: %.1e (projection %.1e, contact %.0e)'%(l,a,Cadj(T,r0,l),np.exp(-((r0-1)/l)**2)) for l,a in zip(L,c1)))
    c1,_,_,_=direct(T,[(1.1,.099),(1.5,.4),(2.5,.4)],3.,f=(cf,cd)); c0,_,_,_=direct(T,[(.6,.4),(.3,.2)],3.,f=(cf,cd)); print('  compactly supported bumps outside (1.1,l=.099),(1.5,.4),(2.5,.4):',c1,' same shape inside (.6,.4),(.3,.2):',c0)
    print(' nonlinear runs +-a, r0=.3: odd part/a and even part/a^2')
    for l in (.1,.05,.025):
        o,R2,T2,q,_=functional(T+HE); res=[]
        for a in (2e-4*l,1e-4*l):
            X=[]
            for s in (a,-a,0.):
                C,h,R,u,Tb=state(B,S,T,N,1.03); rc=R/1.03; out=march(C,h+s*bump(C.o.x*R,.3*rc,l*rc),R,u,Tb+HE+2e-3,store=1,trim=False)[1]; out=[z for z in out if -np.log(B.us-z[0])<T2+1e-3]; X.append(q@last(out,T2,o.x*R2,C.o)[:,0]*np.exp(-LAM*(T2-Tb)))
            res.append(((X[0]-X[1])/2/a,(X[0]+X[1]-2*X[2])/2/a**2))
        print('  l %.3f a=2e-4 l: odd %.4e even %.3e | half a: odd %.4e even %.3e | even*l %.3e'%(l,*res[0],*res[1],res[1][1]*l),flush=True)
