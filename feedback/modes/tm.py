"""Verified evaluation on boxes. Double precision with explicit remainder bounds (IEEE arithmetic, rounding constant EPS larger than the standard one); base data by ball arithmetic (Arb).
A function on the boxes sg=sg_c+hx*x, s=c+r*y (|x|<=1; |y|<=1, or 0<=y<=1 if c=0) is stored as sum_{i<KX,j<KY} c_ij x^i y^j + sum_j e_j(x,y) y^j, |e_j|<=E_j. Vectorized over the sg cells (axis 0)."""
import os,sys,pickle; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import guard
sys.dont_write_bytecode=True; os.environ.setdefault('OMP_NUM_THREADS','1'); H=os.path.dirname(os.path.abspath(__file__))
import numpy as np, flint
from math import comb,factorial
from flint import arb,arb_series,arb_poly,ctx
KX,KY=5,7; EPS=2.**-46; J=18; NN=200; MM=100; DISC=.027; DISC2=.005; UPF=1+1e-9
class TM:
    __array_priority__=100; __slots__=('c','e')
    def __init__(s,c,e): s.c,s.e=c,e
    def nrm(s): return abs(s.c).sum(1)                                        # per y-degree
    def __add__(a,b):
        if not isinstance(b,TM): c=a.c.copy(); c[:,0,0]+=b; e=a.e.copy(); e[:,0]+=EPS*abs(c[:,0,0]); return TM(c,e)
        c=a.c+b.c; return TM(c,(a.e+b.e)*UPF+EPS*abs(c).sum(1))
    __radd__=__add__
    def __neg__(a): return TM(-a.c,a.e)
    def __sub__(a,b): return a+(-b)
    def __rsub__(a,b): return (-a)+b
    def __mul__(a,b):
        if not isinstance(b,TM):
            b=np.asarray(b,float); b=b if b.ndim==0 else b[:,None,None]; c=a.c*b; return TM(c,(a.e*abs(b if b.ndim==0 else b[:,:,0]))*UPF+EPS*abs(c).sum(1))
        n=max(len(a.c),len(b.c)); c=np.zeros((n,KX,KY)); X,Y=abs(a.c),abs(b.c)
        for i in range(KX):
            for j in range(KY): c[:,i:,j:]+=a.c[:,i,j,None,None]*b.c[:,:KX-i,:KY-j]
        ct=np.concatenate([np.cumsum(Y[:,::-1],1)[:,::-1],np.zeros((len(Y),1,KY))],1)          # tails sum_{i>=q}|b_i|
        full=X.sum(1)[:,:,None]*Y.sum(1)[:,None,:]; tx=sum(X[:,i,:,None]*ct[:,KX-i,None,:] for i in range(KX)); An,Bn=X.sum(1),Y.sum(1)
        P=tx+EPS*full+(An[:,:,None]*b.e[:,None,:]+a.e[:,:,None]*(Bn+b.e)[:,None,:]); e=np.zeros((n,KY))
        for i in range(KY):
            for j in range(KY): e[:,min(i+j,KY-1)]+=P[:,i,j]+(full[:,i,j] if i+j>=KY else 0)
        return TM(c,e*UPF)
    __rmul__=__mul__
    def low(a,k,tol=1e-6):
        """coefficients of y^0..y^(k-1) are exactly zero by an algebraic identity: check and set"""
        assert (abs(a.c[:,:,:k]).sum(1)<=a.e[:,:k]+tol).all(),(abs(a.c[:,:,:k]).max(),); c=a.c.copy(); e=a.e.copy(); c[:,:,:k]=0; e[:,:k]=0; return TM(c,e)
def const(v,n): c=np.zeros((n,KX,KY)); c[:,0,0]=v; return TM(c,np.zeros((n,KY)))
def fl(x): return float(x.mid()),float(x.rad())*UPF+abs(float(x.mid()))*2.**-52+1e-300
def ypoly(p,c,r,n):
    """TM (constant in x) of an exact arb_poly p at s=c+r*y, and of derivatives"""
    q=p(arb_poly([c,r])); a=np.zeros((n,KX,KY)); e=np.zeros((n,KY))
    for k in range(q.degree()+1):
        m,d=fl(q[k])
        if k<KY: a[:,0,k]=m; e[:,k]+=d
        else: e[:,KY-1]+=abs(m)+d
    return TM(a,e*UPF)
mi,dat=pickle.load(open(H+'/refAB.pkl','rb')); MU=arb(mi)/arb(2)**150+arb(0,2.**-140); DR=4*(max(d for _,d in dat)*1.001+2.**-277)
cm=lambda k:1 if k==0 else 2
SUPM={}; COEF={}
for i in range(4):
    keep=dat[i][0]
    for m in range(MM):
        z=[keep.get((m,n),(0,0)) for n in range(NN)]
        if any(v!=(0,0) for v in z):
            COEF[i,m]=[(arb(a)*cm(m)*cm(n)/arb(2)**150,arb(b)*cm(m)*cm(n)/arb(2)**150) for n,(a,b) in enumerate(z)]; SUPM[i,m]=sum(float((abs(a)+abs(b)).upper())*1.4**n for n,(a,b) in enumerate(COEF[i,m]))*1.09**m*UPF
def base(c,fields=(0,1)):
    """Taylor coefficients at s=c (exact ball) of A+iB, mode m of w_i(+-xi(s)) e^{-i m log(1-s/2)/(2mu)}: dict (i,sign)->(ms, complex array (nm,J), radius)"""
    old=ctx.cap,ctx.prec; ctx.cap=J; ctx.prec=160; s=arb_series([c,1]); xi=s/(2-s); L=(1-s/2).log()/(2*MU); T=[arb_series([1]),xi]
    for n in range(2,NN): T.append(2*xi*T[-1]-T[-2])
    ph={}; out={}
    for i in fields:
        ms=[m for m in range(MM) if (i,m) in COEF]; R={1:[],-1:[]}
        for m in ms:
            if m not in ph: ph[m]=((L*m).cos(),(L*m).sin())
            co,si=ph[m]; E=[[arb_series([0]),arb_series([0])] for _ in (0,1)]
            for n,(a,b) in enumerate(COEF[i,m]): E[n%2][0]+=T[n]*a; E[n%2][1]+=T[n]*b
            for sg in (1,-1):
                a=E[0][0]+sg*E[1][0]; b=E[0][1]+sg*E[1][1]; R[sg].append([(fl((a*co+b*si)[k]),fl((b*co-a*si)[k])) for k in range(J)])
        for sg in (1,-1): X=np.array(R[sg]); out[i,sg]=(np.array(ms),X[:,:,0,0]+1j*X[:,:,1,0],X[:,:,0,1]+X[:,:,1,1],np.array([SUPM[i,m] for m in ms]))
    ctx.cap,ctx.prec=old; return out
def fieldtm(o,key,sgc,hx,r,ds):
    """TM of the ds-th s-derivative of the field; sgc array of centers"""
    ms,A,R,S=o[key]; n=len(sgc); f=ms/2.; ph=np.exp(1j*np.outer(sgc,f)); c=np.zeros((n,KX,KY)); e=np.zeros((n,KY)); fx=np.array([(1j*f*hx)**l/factorial(l) for l in range(KX)]); tx=(f*hx)**KX/factorial(KX)*np.exp(f*hx)
    for k in range(J-ds):
        w=factorial(k+ds)/factorial(k)*r**k; a=A[:,k+ds]*w; aa=abs(a)
        if k<KY: c[:,:,k]=((ph*a)@fx.T).real; e[:,k]+=(aa*tx).sum()+(R[:,k+ds]*w*np.exp(f*hx)).sum()+EPS*(aa*np.exp(f*hx)).sum()
        else: e[:,KY-1]+=((aa+R[:,k+ds]*w)*np.exp(f*hx)).sum()
    q=r/DISC; assert q<.3; tail=sum(factorial(k+ds)/factorial(k)*q**k for k in range(J-ds,J-ds+80))*1.01/DISC**ds; e[:,KY-1]+=S.sum()*tail
    # dropped part of the reference: Cauchy on discs of radius DISC2; per y-degree
    for k in range(KY): e[:,k]+=DR*factorial(k+ds)/factorial(k)*(r/DISC2)**k/DISC2**ds*(1 if k<KY-1 else 100)
    assert r<=DISC2*.8 ; return TM(c,e*UPF)
def pd(M,n):
    """all matrices of the TM family (list of lists, entry (i,j) i<=j, symmetric) positive definite on each box? returns boolean array and the margin (min eigenvalue after diagonal scaling minus bounds)"""
    N=len(M[0][0].c); C=np.zeros((N,n,n)); Fx=np.zeros((N,n,n)); Fy=np.zeros((N,n,n)); E=np.zeros((N,n,n))
    for i in range(n):
        for j in range(n):
            t=M[min(i,j)][max(i,j)]; C[:,i,j]=t.c[:,0,0]; Fx[:,i,j]=t.c[:,1,0]; Fy[:,i,j]=t.c[:,0,1]; E[:,i,j]=abs(t.c).sum((1,2))-abs(t.c[:,0,0])-abs(t.c[:,1,0])-abs(t.c[:,0,1])+t.e.sum(1)+1e-13*abs(t.c).sum((1,2))
    d=np.einsum('kii->ki',C); good=(d>0).all(1); d=1/np.sqrt(np.where(d>0,d,1)); S=d[:,:,None]*d[:,None,:]; b=(abs(E)*S).sum(2).max(1)*UPF+1e-9; mg=np.full(N,np.inf)
    for x in (-1,1):
        for y in (-1,1): mg=np.minimum(mg,np.linalg.eigvalsh((C+x*Fx+y*Fy)*S)[:,0]-b)
    return good&(mg>0),np.where(good,mg,-9)
