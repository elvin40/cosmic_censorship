"""Multiprecision spectral-element version of exactser.py for analytic data h. Labels split into panels; Gauss nodes p in y, p+1 in v on each panel (never equal). On a diagonal cell all formulas are continued analytically to v<y. gmpy2 mpfr, object arrays."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib'))
import gmpy2,numpy as np
from gmpy2 import mpfr
def setp(b): gmpy2.get_context().precision=b
def leg(p):
    """Gauss-Legendre nodes, weights on [-1,1] in mpfr"""
    xs=[];pi=gmpy2.const_pi()
    for i in range(p):
        x=gmpy2.cos(pi*(mpfr(i)+mpfr('0.75'))/(p+mpfr('0.5')))
        for _ in range(12):
            a,b=mpfr(1),x
            for k in range(2,p+1): a,b=b,((2*k-1)*x*b-(k-1)*a)/k
            dp=p*(x*b-a)/(x*x-1);dx=b/dp;x-=dx
            if abs(dx)<mpfr(2)**(-gmpy2.get_context().precision+12): break
        xs.append((x,2/((1-x*x)*dp*dp)))
    xs=xs[::-1];return np.array([a for a,_ in xs],object),np.array([b for _,b in xs],object)
def bary(x):
    w=[]
    for i in range(len(x)):
        q=mpfr(1)
        for j in range(len(x)):
            if j!=i: q*=2*(x[i]-x[j])
        w.append(1/q)
    return np.array(w,object)
def lag(x,w,t):
    """row of Lagrange basis at t"""
    d=t-x
    for i in range(len(x)):
        if d[i]==0: r=np.array([mpfr(0)]*len(x),object);r[i]=mpfr(1);return r
    q=w/d;return q/q.sum()
class S:
    def __init__(s,br,p):
        br=[mpfr(b) for b in br];P=len(br)-1;s.P,s.p=P,p;xy,wy=leg(p);xv,wv=leg(p+1);by,bv=bary(xy),bary(xv);gx,gw=leg(p+2)
        s.h=[(br[i+1]-br[i])/2 for i in range(P)];s.c=[(br[i+1]+br[i])/2 for i in range(P)]
        s.y=np.concatenate([s.c[i]+s.h[i]*xy for i in range(P)]);s.v=np.concatenate([s.c[i]+s.h[i]*xv for i in range(P)])
        def intm(x,w,a,b):      # weights of int_a^b on reference panel for basis (x,w)
            m,l=(a+b)/2,(b-a)/2;return sum(gw[k]*l*lag(x,w,m+l*gx[k]) for k in range(len(gx)))
        one=mpfr(1)
        s.Yv=np.array([intm(xy,by,-one,t) for t in xv],object)      # (p+1,p) int_{-1}^{v} dy
        s.Yy=None;s.wy,s.wv=wy,wv
        s.Vv=np.array([[intm(xv,bv,yy,vv) for vv in xv] for yy in xy],object)     # (p,p+1,p+1) int_y^v
        intq=lambda a,b,y0,q:(lambda mm,l:sum(gw[k]*l*(mm+l*gx[k]-y0)**q*lag(xv,bv,mm+l*gx[k]) for k in range(len(gx))))((a+b)/2,(b-a)/2)
        s.Vq={q:np.array([[intq(yy,vv,yy,q) for vv in xv] for yy in xy],object) for q in (1,2)};s.Vqe={q:np.array([intq(yy,one,yy,q) for yy in xy],object) for q in (1,2)};s.rg=xv[None,:]-xy[:,None]      # zeros of order q at w=y built in
        s.Vend=np.array([intm(xv,bv,yy,one) for yy in xy],object)                # (p,p+1) int_y^1
        s.V0=np.array([intm(xv,bv,-one,vv) for vv in xv],object)                 # (p+1,p+1) int_{-1}^v
        s.Yto=np.array([intm(xy,by,-one,yy) for yy in xy],object)                # (p,p) int_{-1}^{y_i}
        s.dg=np.array([lag(xv,bv,yy) for yy in xy],object)                       # value at v=y
        s.N,s.Q=P*p,P*(p+1);s.gap=s.v[None,:]-s.y[:,None];s.mask=np.array([[j//(p+1)>=i//p for j in range(s.Q)] for i in range(s.N)])
        s.xv,s.bv,s.xy,s.by=xv,bv,xy,by
    def z(s): return np.full((s.N,s.Q),mpfr(0),object)
    def I(s,f,q=0):              # int_y^v f dw at fixed y; f=O((w-y)^q)
        P,p=s.P,s.p;o=s.z()
        for a in range(P):
            Yi=slice(a*p,a*p+p);J=slice(a*(p+1),(a+1)*(p+1));F=f[Yi,J]/(s.rg**q if q else 1);A,B=(s.Vq[q],s.Vqe[q]) if q else (s.Vv,s.Vend);o[Yi,J]=s.h[a]*np.array([A[i].dot(F[i]) for i in range(p)],object);acc=s.h[a]*(B*F).sum(1)
            for b in range(a+1,P):
                J=slice(b*(p+1),(b+1)*(p+1));F=f[Yi,J];o[Yi,J]=acc[:,None]+s.h[b]*F.dot(s.V0.T);acc=acc+s.h[b]*F.dot(s.wv)
        return o
    def Yint(s,f):               # int_0^y f dy' at fixed v
        P,p=s.P,s.p;o=s.z();acc=np.full(s.Q,mpfr(0),object)
        for a in range(P):
            Yi=slice(a*p,a*p+p);J=slice(a*(p+1),s.Q);F=f[Yi,J];o[Yi,J]=acc[None,J]+s.h[a]*s.Yto.dot(F);acc[J]=acc[J]+s.h[a]*s.wy.dot(F)
        return o
    def diag(s,f):
        p=s.p;return np.array([s.dg[i%p].dot(f[i,(i//p)*(p+1):(i//p+1)*(p+1)]) for i in range(s.N)],object)[:,None]
    def arrive(s,Ky):            # K(v,v) at nodes v from K_y
        p=s.p;o=[]
        for j in range(s.Q):
            b=j//(p+1);t=sum((s.h[a]*s.wy.dot(Ky[a*p:a*p+p,j]) for a in range(b)),mpfr(0));o.append(t+s.h[b]*s.Yv[j%(p+1)].dot(Ky[b*p:b*p+p,j]))
        return np.array(o,object)
def series(s,h0,n):
    """h0: array at nodes v. returns c_k (N,Q) at labels and arrival arrays"""
    z=s.z;one=z()+mpfr(1);h=[np.repeat(np.array(h0,object)[None,:],s.N,0)];K=[z()];lam=[one];C=[np.full((s.N,1),mpfr(1),object)];g=[one];lg=[z()];r=[];ir=[];ph=[];th=[];hl=[];Ky=[None];KA=[None]
    G=np.where(s.mask,s.gap,mpfr(1));cv=lambda a,b,k:sum(a[i]*b[k-i] for i in range(k+1))
    mk=lambda f:np.where(s.mask,f,mpfr(0));T2=[];ir2=[];J=[]
    for k in range(n):
        r.append(mk(s.I(lam[k])));ir.append(mk(1/G) if k==0 else mk(-sum(r[i]*ir[k-i] for i in range(1,k+1))*(1/G)));ir2.append(cv(ir,ir,k))
        hl.append(s.I(cv(h,lam,k)));ph.append(cv(hl,ir,k));th.append(mk(h[k]-ph[k]));T2.append(cv(th,th,k));t2l=[cv(T2,lam,i) for i in (k,)];TL.append(t2l[0]) if k else TL.__init__(t2l)
        lg.append(s.I(cv(TL,ir,k),1));J.append(s.I(cv(TL,g,k),2));CR=[cv(C,ir2,i) for i in range(k+1)];q=mk(cv(CR,J,k));Ky.append(q);K.append(s.Yint(q));KA.append(s.arrive(q));m=k+1
        lam.append(sum(-i*K[i]*lam[m-i] for i in range(1,m+1))/m);g.append(sum(i*lg[i]*g[m-i] for i in range(1,m+1))/m);D=[None]+[s.diag(K[i]) for i in range(1,m+1)];C.append(sum(-i*D[i]*C[m-i] for i in range(1,m+1))/m)
        if m<n: h.append(s.Yint(mk(sum(Ky[i]*th[m-i] for i in range(1,m+1)))))
    la=[np.full(s.Q,mpfr(1),object)]
    for m in range(1,n+1): la.append(sum(-i*KA[i]*la[m-i] for i in range(1,m+1))/m)
    return [-l for l in lam[1:]],[-l for l in la[1:]]
TL=[]
def hank(c):
    """scaled pivots: LDL pivots of unit-diagonal Hankel matrices (positive iff positive definite); returns [min pivot per matrix size list] for shift 0,1"""
    f=mpfr(1);m=[]
    for k,q in enumerate(c): f=f*k if k else mpfr(1);m.append(f*q)
    o=[]
    for sh in (0,1):
        d=(len(m)-sh+1)//2;A=[[m[i+j+sh] for j in range(d)] for i in range(d)];piv=[]
        for i in range(d):
            if A[i][i]<=0: piv.append(float(A[i][i]/m[2*i+sh]));break
            piv.append(float(A[i][i]/m[2*i+sh]))
            for a in range(i+1,d):
                q=A[a][i]/A[i][i]
                for b in range(i,d): A[a][b]-=q*A[i][b]
        o.append(piv)
    return o
if __name__=='__main__':
    import time;setp(170);t=time.time();s=S([0,mpfr('0.3'),1],int(sys.argv[1]));print('setup',time.time()-t)
    from exactser import coeffs,Y,X,ev;h=lambda v:v**2-2*v**3
    t=time.time();c,a=series(s,[h(v) for v in s.v],5);print('series',time.time()-t);from flint import fmpq
    E=coeffs(h(Y+X),5);q=[float(a[k][-1]) for k in range(5)];V=s.v[-1];n_,d_=V.as_integer_ratio();e=ev(E,fmpq(int(n_),int(d_)),fmpq(int(n_),int(d_)))
    F=lambda z:mpfr(int(z.p))/mpfr(int(z.q));print('arrival rel.err',[float(a[k][-1]/F(e[k])-1) for k in range(5)]);n1,d1=s.y[3].as_integer_ratio();e=ev(E,fmpq(int(n1),int(d1)),fmpq(int(n_),int(d_)));print('label rel.err',[float(c[k][3,-1]/F(e[k])-1) for k in range(5)])
