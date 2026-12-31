"""(1) Checks the closed system (S) with cones labeled by tau = V - r(ray V): p = (-r_y)/(-r_y at V) = exp(-int_v^V A lam), K(V) = int A(tau,V) dtau, M = 2m = int theta^2(1-mu)lam.
(2) Sign of the Hessian (tent basis, M cells) of K, e^-K, r, log r at fixed labels (y,w) and of K, lam, A, 2m, p, r at fixed (tau,w). Printed: (min eig, max eig)/largest abs eig over sample points."""
import sys;sys.path[:0]=['../pairing','../review_scan','../scan']
from jet import *
from fullhess import tents
@nb.njit(cache=True,error_model='numpy')
def fields(v,h0,d0):
    """jets (t^0,t^1,t^2/2 coefficients) of K,h,r,L(log g),k=K_y on all cones"""
    N=len(v);h=np.zeros((3,N));h[0]=h0;h[1]=d0;K=np.zeros((3,N));a,b,c,e=np.zeros((3,N)),np.zeros((3,N)),np.zeros((3,N)),np.zeros((3,N));O=np.zeros((5,3,N,N))
    T=lambda A,j:(A[0,j],A[1,j],A[2,j])
    for i in range(N):
        rhs(v,h,K,i,N,a,b);r=I=L=qp=(0.,0.,0.);lp=ex(sc(T(K,i),-1.));hp=T(h,i)
        for z in range(3):
            for j in range(N): O[0,z,i,j]=K[z,j];O[1,z,i,j]=h[z,j];O[4,z,i,j]=a[z,j] if j>i else 0
        for j in range(i+1,N):
            d=v[j]-v[j-1];l=ex(sc(T(K,j),-1.));dr=sc(add(l,lp),d/2);r=add(r,dr);hj=T(h,j);I=add(I,sc(mul(dr,add(hj,hp)),.5));t=add(hj,sc(mul(I,inv(r)),-1.));q=mul(mul(t,t),inv(r));L=add(L,sc(mul(dr,add(q,qp)),.5))
            for z in range(3): O[2,z,i,j]=r[z];O[3,z,i,j]=L[z]
            lp=l;hp=hj;qp=q
        if i==N-1: break
        d=v[i+1]-v[i];rhs(v,h+d*b,K+d*a,i+1,N,c,e)
        for z in range(3):
            for j in range(i+1,N): h[z,j]+=d*(b[z,j]+e[z,j])/2;K[z,j]+=d*(a[z,j]+c[z,j])/2
    return O
class Jt:
    def __init__(s,*a): s.a=a
    def __mul__(s,o): return Jt(*mul(s.a,o.a))
    def __add__(s,o): return Jt(*add(s.a,o.a))
    def s(s,x): return Jt(*sc(s.a,x))
def J1(f,a): return Jt(*f(a.a))
def quant(v,h,d):
    O=fields(v,h,d);N=len(v);K,H,r,L,k=[Jt(*O[i]) for i in range(5)];Kc=Jt(*[np.diag(x)[:,None]*np.ones((1,N)) for x in K.a])
    dy=lambda A:np.gradient(A,v,axis=0,edge_order=2)
    lam=J1(ex,K.s(-1));g=J1(ex,L);eKc=J1(ex,Kc.s(-1))
    one=Jt(1.,0.,0.);kr=k*r;mry=g*eKc+kr.s(-1)                  # K_y r=(g-gbar)e^-Kc, -r_y = gbar e^-Kc
    with np.errstate(all='ignore'):
        A=k*J1(inv,mry);mu=kr*J1(inv,g*eKc);M=mu*r;end=Jt(*[x[:,-1:]*np.ones((1,N)) for x in mry.a]);p=mry*J1(inv,end)
        y={'K':K.a,'lam':lam.a,'r':r.a,'logr':(np.log(r.a[0]),r.a[1]/r.a[0],r.a[2]/r.a[0]-(r.a[1]/r.a[0])**2/2)}
        ra=r.a;rV=[x[:,-1:] for x in ra];ry=-end.a[0][:,:1];rty=-end.a[1][:,:1];ryy=dy(ry);y1=-rV[1]/ry;y2=-(2*rV[2]+2*rty*y1+ryy*y1**2)/ry
        def tr(F): Fy=dy(F[0]);return (F[0],F[1]+Fy*y1,(2*F[2]+2*dy(F[1])*y1+dy(Fy)*y1**2+Fy*y2)/2)
        x={n:tr(q.a) for n,q in dict(K=K,lam=lam,A=A,M=M,p=p,r=r).items()}
    return y,x,(A,M,p,lam,r,H,mry,mu)
if __name__=='__main__':
    for k,x in (('control',.9),('rand3',.95)):
        R,f=EL.L()[k]
        for N in (201,401,801):
            v=np.linspace(0,R,N);h=f(v+1e-300);h=h*EL.thr(v,h)*x;y,_,(A,M,p,lam,r,H,mry,mu)=quant(v,h,0*h);i=N//3;s=slice(i+1,N);tz=lambda q,z:float(np.sum((q[1:]+q[:-1])/2*np.diff(z)))
            ch=[tz(np.r_[(A.a[0]*mry.a[0])[:-1,-1],0],v)-y['K'][0][-1,-1]]
            j=N//3+N//4;ch.append(np.exp(-tz((A.a[0]*lam.a[0])[i,j:],v[j:]))-p.a[0][i,j])
            hh=H.a[0][i];lm=lam.a[0][i];w=np.arange(i,N);cu=lambda q:np.r_[0,np.cumsum((q[1:]+q[:-1])/2*np.diff(v[i:]))];rr=cu(lm[i:]);
            with np.errstate(all='ignore'): th=hh[i:]-np.where(rr>0,cu((hh*lm)[i:])/rr,hh[i])
            m=np.r_[0,mu.a[0][i,i+1:]];ch.append(cu(th**2*(1-m)*lm[i:])[-1]-M.a[0][i,-1]);print('check (S)',k,N,'K(V), p, 2m errors:',*['%.1e'%z for z in ch],'sizes %.3g %.3g %.3g'%(y['K'][0][-1,-1],p.a[0][i,j],M.a[0][i,-1]),flush=True)
    Mc,q=14,int(sys.argv[1]) if len(sys.argv)>1 else 14;N=Mc*q+1;B=tents(Mc,q)
    for k in ('control','pair','rand1','rand3','inner'):
        for x in (.3,.9,.99):
            R,f=EL.L()[k];v=np.linspace(0,R,N);h=f(v+1e-300);h=h*EL.thr(v,h,1e-9)*x;S={};n=len(B)
            for i in range(n):
                for j in range(i+1):
                    a,b,_=quant(v,h,B[i]+B[j] if i!=j else B[i])
                    for t,D in (('y',a),('tau',b)):
                        for z,F in D.items(): S[t,z,i,j]=F[2]
            out={}
            for iy in np.linspace(.15,.85,8):
                for iw in (.3,.5,.7,.85,1.):
                    a,b=int(iy*(N-1)),int(iw*(N-1))
                    if b<a+3: continue
                    for t,z in {(t,z) for (t,z,_,_) in S}:
                        X=np.zeros((n,n))
                        for i in range(n):
                            X[i,i]=2*S[t,z,i,i][a,b]
                            for j in range(i): X[i,j]=X[j,i]=S[t,z,i,j][a,b]-S[t,z,i,i][a,b]-S[t,z,j,j][a,b]
                        e=np.linalg.eigvalsh(X);s=np.abs(e).max()+1e-300;o=out.setdefault((t,z),[9,-9]);o[0]=min(o[0],e[0]/s);o[1]=max(o[1],e[-1]/s) if s>1e-9 else o[1]
            print(k,x,N,' '.join('%s:%s[%.3f,%.3f]'%(t,z,*out[t,z]) for t,z in sorted(out)),flush=True)
