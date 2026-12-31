"""Numerical test of Lemma 3 (perturbed slice r=u_+ - delta v, Delta=delta m) along the WHOLE homogeneous path, and of the 4-dimensional null expansions on it.
u,H homogeneous of degree 2,4, given by Fourier samples; general functional (Er,Q) in polar form, no use of sph.cpp."""
from hom import *; from npath import make, NM; from lib import info
import check4d
def series(y,ph,ders=3):
    o=[y[0]+0*ph]+[0*ph for _ in range(ders)]
    for n in range(1,(len(y)-1)//2+1):
        w=2*n; a,b=y[2*n-1],y[2*n]; f=a*np.cos(w*ph)+b*np.sin(w*ph); h=b*np.cos(w*ph)-a*np.sin(w*ph); o=[o[0]+f,o[1]+w*h,o[2]-w*w*f,o[3]-w**3*h]
    return o
def f2y(f,n=30): c=np.fft.rfft(f)/len(f); o=[c[0].real]; [o.extend([2*c[2*j].real,-2*c[2*j].imag]) for j in range(1,n+1)]; return np.array(o)
def ErQhom(e,c,U,H,sig,ph):
    """|x|=1. U,H lists of phi-derivatives; everything in the polar frame. sig: weight of the inhomogeneous terms"""
    al,be=e+c,e-c; S=e+c*np.cos(2*ph); Sp=-2*c*np.sin(2*ph); Spp=-4*c*np.cos(2*ph); u,u1,u2=U[:3]; h,h1,h2=H[:3]
    # a=grad u+J grad S: a_r=2u-S', a_p=u'+2S ; b_r=4H, b_p=H'-sig S (gauge B=-SJx)
    ar,arp=2*u-Sp,2*u1-Spp; ap,app=u1+2*S,u2+2*Sp; br,brp=4*h,4*h1; bp,bpp=h1-sig*S,h2-sig*Sp; da=4*u+u2; db=16*h+h2-sig*Sp   # div(-S J x)=-S'
    F=u+e*S; Fp=u1+e*Sp; De=F-(ar**2+ap**2)/4; Dp=Fp-(ar*arp+ap*app)/2; D=u*u+S*S; Dph=2*(u*u1+S*Sp)
    X=sig*D+(ar*br+ap*bp)/2; Xp=sig*Dph+(arp*br+ar*brp+app*bp+ap*bpp)/2; N=br**2+bp**2; Np=2*(br*brp+bp*bpp); L=X*X+De*N; Lp=2*X*Xp+Dp*N+De*Np
    A=lambda f,fp,n:(ar*n*f+ap*fp)/2; B=lambda f,fp,n:br*n*f+bp*fp    # (a/2).grad, b.grad on degree n
    # degrees: X 4, N 6, L 8, Delta 2
    dV=B(X,Xp,4)+X*db-A(N,Np,6)-N*da/2; VL=X*B(L,Lp,8)-N*A(L,Lp,8); dU=A(X,Xp,4)+X*da/2+B(De,Dp,2)+De*db; UL=X*A(L,Lp,8)+De*B(L,Lp,8)
    Er=2*u*sig*X*L+N*L/2-(L*dV-VL/2)/2; Es=UL/2-L*dU; Q=De*Er**2-X*Er*Es-N*Es**2/4; s=(2*np.abs(u*X)*sig+N/2)*L; return Er/s,Q/(De*s*s),De,X,L
if __name__=='__main__':
    cst=lambda e:(e if e>=.5 else e*e+.25)/np.sqrt(1+e*e)
    from midell import k2of
    fine=np.arange(256)*np.pi/256; rng=np.random.default_rng(0)
    for e,f in [(2,.8),(2,.97),(2,.999),(1,.99),(5,.99),(.7,.98),(.5,.97),(.3,.97),(.1,.95)]:
        c=f*cst(e); k=np.sqrt(k2of(e,c)); h=Hom(e,k); segs,m,_=make(1,e,k,1); i=info(1,e,k,0); w=i[4]
        W=(h.e*((__import__('midell').Qell(h.C))@h.e)).sum(0)/w; gb=lambda y:y[0]*h.HDs+y[1]*W**2+sum(y[2+2*j]*np.cos(2*(j+1)*ph)+y[3+2*j]*np.sin(2*(j+1)*ph) for j in range(NM))
        # H_D in the gauge B=-S J x : solve Cx.grad H=-D-Cx.B with Cx.B=-S c_phi
        h.HDs=h.inv@(-h.D+h.S*h.cp); Y1={sg:[s for s in segs if s[1]==sg and s[0]==1][0][3] for sg in (1,-1)}
        X1=h.tr_(gb(np.r_[0,Y1[1][1:]]),4); g=h.grad(h.HDs,4); N=(g[0])**2+(g[1]-h.S)**2; mm=X1**2/N; mm/=mm.mean()
        v=np.linalg.solve(np.diag(2*h.cr-1)+h.cp[:,None]*DM,mm); assert v.min()>0
        res=[]
        for dl in (1e-4*k,1e-6*k,1e-8*k):
            uy=f2y(h.u-dl*v); U=series(uy,fine); lo=9; lq=9; X2=h.tr_(gb(np.r_[0,Y1[-1][1:]]),4); path=[]
            for s in segs[:len(segs)//2]+segs[len(segs)//2:]:
                if s[0]==0: path+=[(1-l)*s[2]+l*s[3] for l in np.linspace(0,1,9)]
                elif s[1]==1: path+=[(1.,l*X1) for l in np.r_[0,np.geomspace(1e-7,1,70)]]
                else: # negative X: profile p_+ while |X| is small, log-linear change to p_- at |X|=l0, then p_-
                    l0=1e-2; path+=[(1.,-l*X1) for l in np.geomspace(1e-7,l0,50)]+[(1.,-l0*np.exp((1-q)*np.log(X1)+q*np.log(-X2))) for q in np.linspace(0,1,9)]+[(1.,l*X2) for l in np.geomspace(l0,1,30)]
                gH=lambda y:gb(y) if isinstance(y,np.ndarray) else h.HDs+h.inv@y[1]
            for y in path:
                H=series(f2y(gH(y)),fine); E,Q,De,X,L=ErQhom(e,c,U,H,y[0],fine); lo=min(lo,E.min()); lq=min(lq,(Q*De).min() if 0 else Q.min())
            res.append((f'{dl:.1e}',round(De.min()/dl,3),round(lo,3),round(lq,3)))
        # 4d check on random members of the path with the middle delta
        dl=1e-4*k; uy=f2y(h.u-dl*v); bad=0; nn=0; tmax=-9
        ser=lambda y,q:y[0]+sum(y[2*j-1]*np.cos(2*j*q)+y[2*j]*np.sin(2*j*q) for j in range(1,(len(y)-1)//2+1))
        for _ in range(40):
            y=path[rng.integers(len(path))]
            if y[0]<1e-3: continue
            hy=f2y(gH(y))/y[0]; emb=lambda a,b:((a*a+b*b)*ser(uy,np.arctan2(b,a)),a,b,(a*a+b*b)**2*ser(hy,np.arctan2(b,a))); q=rng.uniform(0.1,3); t1,t2,_,_=check4d.theta((e,c),emb,(np.cos(q),np.sin(q)),h=1e-3 if abs(e)<4 else 5e-4); nn+=1; bad+=not(t1<0 and t2<0); tmax=max(tmax,t1,t2)
        print(f'eps {e} c/c* {f} k {k:.4f}: (delta, min Delta/delta, min Er, min Q/Delta normalised)',res,'| 4d points',nn,'not trapped',bad,'max theta %.3g'%tmax,flush=True)
