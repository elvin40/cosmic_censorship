"""Referee's own linearized flow for p = d_x(delta h), label of the center. Only the stored background values h(t,x) are shared with the reviewed code.
Moving grid: y = asinh(x/g) - log((1-x+e1)/(1+e1)), g = rho_c(t)/2, nodes uniform in s = y/Y(t), so the core AND the neighborhood of the past cone x=1 are resolved.
Transport: upwind-biased 5th-order differences. Integrals: local 6-point interpolation. Time: RK4 on the full matrix.
usage: flow.py NAME N   -> data/NAME_N.npz with the segment maps between the phases, and the background on the grid at these phases"""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','3'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','3'); sys.dont_write_bytecode=True
import numpy as np
D=os.path.dirname(os.path.abspath(__file__)); F=D+'/..'; sys.path[:0]=[F+'/cone_long_period',F+'/ladder']; import solver
FILES={'1':F+'/center_tools/st/s1B','2':F+'/cone_long_period/st/s2B','3':F+'/cone_long_period/st/s3B','4':F+'/cone_long_period/st/s4C','5':F+'/cone_long_period/st/s5B','6':F+'/cone_long_period/st/t6c','7':F+'/cone_long_period/st/y7','32':F+'/cone_long_period/st/d32B','51':F+'/cone_long_period/st/d51B','21':F+'/cone_long_period/st/d21B'}
TAU=(-.5,0.,.25,.5,.75,1.,1.5)
def lagw(x,z,der):
    """weights of the interpolation polynomial through nodes z: derivative at x, or integral from x[0] to x[1]"""
    n=len(z); P=[np.poly1d(np.poly([z[j] for j in range(n) if j!=i]))/np.prod([z[i]-z[j] for j in range(n) if j!=i]) for i in range(n)]
    return np.array([np.polyder(q)(x) if der else np.polyint(q)(x[1])-np.polyint(q)(x[0]) for q in P])
def ops(N):
    """unit spacing: Dp (information from the right), Dm (from the left), C (cumulative integral)"""
    Dp=np.zeros((N,N)); Dm=Dp.copy(); C=Dp.copy(); c={}
    def w(off,n,der,a): k=(off,n,der,a); c.setdefault(k,lagw(a if der else (a,a+1),np.arange(n)*1.,der)); return c[k]
    for i in range(N):
        l=min(max(i-2,0),N-6); Dp[i,l:l+6]=w(0,6,True,i-l); l=min(max(i-3,0),N-6); Dm[i,l:l+6]=w(0,6,True,i-l)
        if i: l=min(max(i-3,0),N-6); C[i]=C[i-1]; C[i,l:l+6]+=w(0,6,False,i-1-l)
    return Dp,Dm,C
class Flow:
    def __init__(b,nm,N,e1=3e-4,gf=.5):
        b.nm,b.N,b.e1,b.gf=nm,N,e1,gf; b.s0,b.h0,b.H=solver.load(FILES[nm]); b.sg=float(np.load(FILES[nm]+'.npz')['sg']); b.s=np.arange(N)/(N-1); b.Dp,b.Dm,b.C=ops(N); b.Dp*=N-1; b.Dm*=N-1; b.C/=N-1
        n=8192; t=np.arange(n)*b.H/n; o=b.s0.o; B0=np.concatenate([o.fields(b.s0.at(b.h0,q))[2][:,0] for q in np.array_split(np.arange(n)/n,32)]); w=B0*np.exp(-t)*b.H/n; w0=np.append(w,w[0]*np.exp(-b.H)); I=np.r_[0,np.cumsum((w0[1:]+w0[:-1])/2)]
        b.rc=(I[-1]/(1-np.exp(-b.H))-I[:-1])*np.exp(t); b.B0=B0; b.n=n; b.smin=np.argmin(b.rc)/n
    def per(b,a,sig): return np.interp((sig%1)*b.n,np.arange(b.n+1),np.append(a,a[0]))
    def hat(b,sig,x): m=np.floor(sig); return (b.s0.at(b.h0,sig-m)@b.s0.o.ev(np.minimum(x,1.)).T)[0]*b.sg**m
    def grid(b,sig):
        r=b.per(b.rc,sig); B0=b.per(b.B0,sig); g=b.gf*r; gd=b.gf*(r-B0); F=lambda x:np.arcsinh(x/g)-np.log((1-x+b.e1)/(1+b.e1)); Y=F(1.); y=b.s*Y; x=np.minimum(g*np.sinh(np.minimum(y,np.arcsinh(1/g))),1.)
        lo,hi=np.zeros(b.N),np.ones(b.N)
        for _ in range(60):
            f=F(x)-y; hi=np.where(f>0,x,hi); lo=np.where(f<=0,x,lo); z=x-f/(1/np.sqrt(g*g+x*x)+1/(1-x+b.e1)); x=np.where((z>lo)&(z<hi),z,(lo+hi)/2)
        x[0],x[-1]=0,1; Fx=1/np.sqrt(g*g+x*x)+1/(1-x+b.e1); Fr=-x/(g*np.sqrt(g*g+x*x)); Yd=-gd/(g*np.sqrt(g*g+1)); return x,Y/Fx,(b.s*Yd-Fr*gd)/Fx,r,r-B0
    def bg(b,sig,h=None,grid=None):
        x,xs,xt,r,rd=grid or b.grid(sig); h=b.hat(sig,x) if h is None else h; xi=np.r_[0,1/x[1:]]; d=lambda f:(b.Dp@f+b.Dm@f)/2/xs; I=lambda f:b.C@(f*xs)
        hx=d(h); th=xi*I(x*hx); lg=I(th**2*xi); g=np.exp(lg-lg[-1]); G=xi*I(g); G[0]=g[0]; B=G/G[-1]; a=g/G-1; a[0]=0; W=B*xi; sg_=x*hx; V=B*hx+a*W*th; Vx=d(V); return dict(x=x,xs=xs,xt=xt,rc=r,rcd=rd,h=h,hx=hx,th=th,a=a,B=B,W=W,V=V,Vx=Vx,xi=xi,Sx=d(sg_),sgm=sg_)
    def K(b,f):
        """memory operator, from my own differentiation of h_t=(B-x)h_x+(aB/x)theta: K p = (B/x^2){3[(1+a)th^2-a] tau + (1+a)(2 sigma-3 th+th^3) m} + V_x beta"""
        x,xi,a,th,B=(f[k] for k in ('x','xi','a','th','B')); Cx=b.C*f['xs']; tau=xi[:,None]*Cx*x; m=(xi/B)[:,None]*(Cx@((2*th*B)[:,None]*tau)); be=Cx@(((1+a)*xi)[:,None]*m)
        return (B*xi*xi)[:,None]*((3*((1+a)*th**2-a))[:,None]*tau+((1+a)*(2*f['sgm']-3*th+th**3))[:,None]*m)+f['Vx'][:,None]*be
    def L(b,sig):
        f=b.bg(sig); c=(f['B']-f['x']+f['xt'])/f['xs']; c[-1]=0; A=b.K(f); A+=np.maximum(c,0)[:,None]*b.Dp+np.minimum(c,0)[:,None]*b.Dm; i=np.arange(b.N); A[i,i]+=2*f['a']*f['W']-1; return A
    def seg(b,s0,s1,cfl=.45):
        P=np.eye(b.N); s=s0; A=b.L(s); ns=0
        while s<s1-1e-13:
            x,xs,_,r,rd=b.grid(s); ds=min(cfl*xs[0]/(b.N-1)/b.per(b.B0,s)/b.H,.01/b.H,s1-s); dt=ds*b.H; M=b.L(s+ds/2); E=b.L(s+ds)
            k1=A@P; k2=M@(P+dt/2*k1); k3=M@(P+dt/2*k2); k4=E@(P+dt*k3); P+=dt/6*(k1+2*k2+2*k3+k4); A=E; s+=ds; ns+=1
        return P,ns
if __name__=='__main__':
    import time; nm,N=sys.argv[1],int(sys.argv[2]); b=Flow(nm,N); t0=time.time(); f=b.bg(.3); e=1e-4; x=f['x']; ht=(b.hat(.3+e,x)-b.hat(.3-e,x))/(2*e*b.H); rh=(f['B']-x)*f['hx']+f['a']*f['W']*f['th']
    print(nm,'N',N,'H %.6f'%b.H,'rho_c min %.5f at sigma %.4f; residual of the field equation on my grid %.1e of %.1e'%(b.rc.min(),b.smin,abs(ht-rh).max(),abs(ht).max()),'1-x at the last nodes',1-x[-4:],flush=True)
    ph=sorted({round((b.smin+t/b.H)%1,12) for t in TAU}|{round((b.smin+k/16)%1,12) for k in range(16)}); S=[]; n=0
    for a,c in zip(ph,ph[1:]+[ph[0]+1]): P,k=b.seg(a,c); S.append(P); n+=k
    np.savez(D+'/data/%s_%d.npz'%(nm,N),S=np.array(S),ph=np.array(ph)); print(nm,'steps',n,'time %.0f s'%(time.time()-t0),flush=True)
