"""Referee's second discretization. Label coordinates (y,v): cone y starts when ray y arrives, v = initial radius of the ingoing ray.
Unknowns on each ray: h, K (lambda=exp(-K)=d_v r). r=int_y^v lambda dw, K_y=(e^{-Kc(y)}/r^2) int_y^v theta^2 g lambda dw, h_y=K_y theta, du=2e^{-Kc}dy, Kc(y)=K(y,y).
Heun step from label v_i to v_{i+1}: no advection of r, no dropped ray, no adaptive step. Differs from ev.py/red.py in unknowns, step rule and treatment of the center.
run(v,h0,muth) -> code (0 all rays arrived, 1 max mu>=muth, 9 other), n arrived, Kc[], U[], max mu, sup over u of gbar on the last ray"""
import numpy as np, numba as nb
@nb.njit(cache=True,error_model='numpy')
def rhs(v,h,K,i,N,kd,F,out):
    # trapezoid sums from ray i (center). returns max mu, gbar on last ray
    lam=np.exp(-K[i]);r=0.;I=0.;L=0.;J=0.;Q=0.;tp=0.;qp=0.;gp=1.;lp=lam;hp=h[i];ec=np.exp(-K[i]);mm=0.;kd[i]=0.;F[i]=0.;gb=1.
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=np.exp(-K[j]);dr=d*(l+lp)/2;r+=dr;I+=dr*(h[j]+hp)/2;t=h[j]-I/r;q=t*t/r;L+=dr*(q+qp)/2;g=np.exp(L);J+=dr*(g+gp)/2;gb=J/r
        Q+=dr*(t*t*g+tp*tp*gp)/2;kd[j]=ec*Q/(r*r);F[j]=kd[j]*t;m=1-gb/g
        if not m<=mm: mm=m
        lp=l;hp=h[j];tp=t;qp=q;gp=g
    out[0]=mm;out[1]=gb;out[2]=r
@nb.njit(cache=True,error_model='numpy')
def run(v,h0,muth=.995):
    N=len(v);h=h0.copy();K=np.zeros(N);Kc=np.full(N,np.nan);U=np.full(N,np.nan);k1=np.zeros(N);f1=np.zeros(N);k2=np.zeros(N);f2=np.zeros(N);hp=np.zeros(N);Kp=np.zeros(N);o=np.zeros(3);pk=0.;G=1.
    Kc[0]=0.;U[0]=0.
    for i in range(N-1):
        rhs(v,h,K,i,N,k1,f1,o);pk=max(pk,o[0]);G=max(G,o[1])
        if not np.isfinite(o[0]): return 9,i,Kc,U,pk,G
        if o[0]>=muth: return 1,i,Kc,U,pk,G
        d=v[i+1]-v[i]
        for j in range(i+1,N): hp[j]=h[j]+d*f1[j];Kp[j]=K[j]+d*k1[j]
        rhs(v,hp,Kp,i+1,N,k2,f2,o)
        if not np.isfinite(o[0]): return 9,i,Kc,U,pk,G
        for j in range(i+1,N): h[j]+=d*(f1[j]+f2[j])/2;K[j]+=d*(k1[j]+k2[j])/2
        Kc[i+1]=K[i+1];U[i+1]=U[i]+d*(np.exp(-K[i])+np.exp(-K[i+1]))
    return 0,N,Kc,U,pk,G
def grid(R,N,c=None,eps=.1,frac=.6):
    """v_0=0..R, optional logarithmic clustering of a fraction frac at c with core eps"""
    if c is None: return np.linspace(0,R,N)
    a=np.arcsinh(-c/eps);b=np.arcsinh((R-c)/eps);x=np.linspace(0,1,N);F=lambda t:(1-frac)*t/R+frac*(np.arcsinh((t-c)/eps)-a)/(b-a)
    lo=np.zeros(N);hi=np.full(N,float(R))
    for _ in range(80): m=(lo+hi)/2;k=F(m)<x;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    hi[0]=0;hi[-1]=R;return hi
if __name__=='__main__':
    import sys,time;sys.path.insert(0,'../redshift');sys.path.insert(0,'../scan')
    import red;from red import gauss
    p=.227777427554514
    for s in (.3,.9,.99):
        ref=None
        for N in (601,1201,2401):
            v=grid(3.,N);t=time.time();a=run(v,s*gauss(v,p,.35));t=time.time()-t;r=red.grid(3.,N-1);b=red.q(r,s*gauss(r,p,.35));j=[(N-1)//3,(N-1)*3//4,(N-1)*9//10]
            print(s,N,'codes',a[0],b[0],'K dn',a[2][j],'K red',b[6][np.array(j)-1],'U',a[3][j][1],b[5][j[1]-1],'mu',a[4],b[4],'G',a[5],b[2],'t %.2f'%t)
    f=lambda p,N:run(grid(3.,N),gauss(grid(3.,N),p,.35))[0]
    for N in (601,1201,2401):
        lo,hi=.22,.24
        while hi-lo>1e-9:
            m=(lo+hi)/2
            if f(m,N)==0: lo=m
            else: hi=m
        print(N,'threshold',lo,lo/p-1)
