"""EXACT Taylor coefficients c_1..c_n of w=1-lambda in sigma for polynomial data h (rational coefficients). All coefficients are polynomials in (y,x), x=v-y:
  h=sum s^(2k+1) h_k, K=sum sigma^k K_k; M f(y,x)=int_0^1 f(y,t x)dt; rho=M(lam), phi=M(h lam)/rho, theta=h-phi, log g=x M(theta^2 lam/(x rho)), K_y=C rho^-2 M(theta^2 g lam)/x, h_y=K_y theta, C=exp(-K(y,y)).
Every division is exact (asserted)."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib'))
from flint import fmpq,fmpq_mpoly_ctx,Ordering,fmpq_mat
ctx=fmpq_mpoly_ctx.get(('y','x'),Ordering.lex);Y,X=ctx.gens();ONE=ctx.constant(1);Z=ctx.constant(0)
mp_=lambda f,fun:ctx.from_dict({k2:c2 for k2,c2 in (fun(k,c) for k,c in f.to_dict().items())}) if f!=0 else Z
M=lambda f:mp_(f,lambda k,c:(k,c/(int(k[1])+1)))
def divx(f):
    if f==0: return Z
    assert all(k[1]>=1 for k in f.to_dict()),'not divisible';return mp_(f,lambda k,c:((k[0],k[1]-1),c))
mulx=lambda f:f*X
def inty(f):                      # int_0^y dy' at fixed v
    if f==0: return Z
    g=f.compose(Y,X-Y);G=mp_(g,lambda k,c:((k[0]+1,k[1]),c/(int(k[0])+1)));return G.compose(Y,X+Y)
at0=lambda f:ctx.from_dict({k:c for k,c in f.to_dict().items() if k[1]==0}) if f!=0 else Z
def conv(a,b,k): 
    s=Z
    for i in range(k+1):
        if i<len(a) and k-i<len(b) and a[i]!=0 and b[k-i]!=0: s+=a[i]*b[k-i]
    return s
def coeffs(h0,n,log=False):
    """h0: polynomial in Y,X representing h0(v), v=Y+X. returns c_1..c_n (polynomials in y,x)"""
    h=[h0];K=[Z];lam=[ONE];C=[ONE];rho=[];ir=[];ph=[];th=[];hl=[];T2=[];T2l=[];E=[];lg=[Z];g=[ONE];J=[];ir2=[];CR=[];Ky=[Z]
    for k in range(n):                 # K_{k+1} from orders <=k
        rho.append(M(lam[k]))
        ir.append(ONE if k==0 else -sum((rho[i]*ir[k-i] for i in range(1,k+1)),Z))
        ir2.append(conv(ir,ir,k));hl.append(M(conv(h,lam,k)));ph.append(conv(hl,ir,k));th.append(h[k]-ph[k])
        T2.append(conv(th,th,k));T2l.append(conv(T2,lam,k));E.append(conv(T2l,ir,k));lg.append(M(E[k]))          # theta^2 lam/(x rho): log g=x*M(E/x)
        lg[k+1]=mulx(M(divx(E[k])))
        J.append(divx(M(conv(T2l,g,k))));CR.append(conv(C,ir2,k));q=conv(CR,J,k);Ky.append(q);K.append(inty(q))
        m=k+1;lam.append(sum((-i*K[i]*lam[m-i] for i in range(1,m+1)),Z)/m);g.append(sum((i*lg[i]*g[m-i] for i in range(1,m+1)),Z)/m);D=[at0(z) for z in K];C.append(sum((-i*D[i]*C[m-i] for i in range(1,m+1)),Z)/m)
        if m<n: h.append(inty(sum((Ky[i]*th[m-i] for i in range(1,m+1)),Z)))
        if log: print('order',m,'terms',len(K[-1].to_dict()),flush=True)
    return [-l for l in lam[1:]]
def fact(k): return fmpq(1) if k<2 else k*fact(k-1)
def minors(c):
    """c: c_1.. rational values. leading minors of (m_{i+j}) and (m_{i+j+1}), m_k=k! c_{k+1}, all sizes; normalized eigen-free: returns lists of exact dets"""
    m=[fact(k)*q for k,q in enumerate(c)];o=[]
    for sh in (0,1):
        d=1;L=[]
        while sh+2*d-2<len(m): L.append(fmpq_mat(d,d,[m[i+j+sh] for i in range(d) for j in range(d)]).det());d+=1
        o.append(L)
    return o
def ev(P,y,v): return [p(fmpq(y),fmpq(v)-fmpq(y)) if p!=0 else fmpq(0) for p in P]
if __name__=='__main__':
    import time
    c=coeffs(Y+X,2);print([str(q) for q in ev(c,1,1)],'expect 1/24 37/17280');v=Y+X;c=coeffs(v**2,2);print([str(q) for q in ev(c,1,1)],'expect 7/90 4073/729000')
    t=time.time();c=coeffs(v,12);print('h=v n=12',time.time()-t);t=time.time();c=coeffs(1-(1-v)**3,6,True);print(time.time()-t)
