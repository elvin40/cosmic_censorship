"""Certified (ball arithmetic, python-flint): for every K=k^2 in [K1,1) the center-regular self-similar interior satisfies sigma(infinity)>G_inf^2,
so it has a perturbation with rate lambda>1. Also: no smooth interior with 1/2<K<=K1 (the regular orbit is below the barrier at p<=p0).
State (w,P,s,K): w'=2K(1-w)+P w(w^2/K+2w-1), P'=-2qP-P^2(1+2w+w^2/K), s'=E-2s+s^2/E-2Ps, E=((w(1+P)-K)/(w+K))^2. s starts from the lower bound 0.
Method: center enclosure by a Schauder map with interval remainders; Taylor steps with a priori box and mean-value form."""
import sys,time,json,os
from multiprocessing import Pool
from flint import arb,arb_series,ctx
ctx.prec=80; M=12; S=arb_series; ON=[False]; TS=.35   # s is frozen at its lower bound 0 until xi>=TS
def ball(m,r): return arb(m,r)
def mag(x): return x.abs_upper()
def hull(a,b): return a.union(b)
class D:                                         # value + 4 partial derivatives, all arb_series
    __slots__='v','d'
    def __init__(s,v,d): s.v,s.d=v,d
    def __add__(a,b): return D(a.v+b.v,[x+y for x,y in zip(a.d,b.d)]) if isinstance(b,D) else D(a.v+b,a.d)
    __radd__=__add__
    def __neg__(a): return D(-a.v,[-x for x in a.d])
    def __sub__(a,b): return a+(-b)
    def __rsub__(a,b): return (-a)+b
    def __mul__(a,b): return D(a.v*b.v,[x*b.v+a.v*y for x,y in zip(a.d,b.d)]) if isinstance(b,D) else D(a.v*b,[x*b for x in a.d])
    __rmul__=__mul__
    def inv(a): i=1/a.v; j=-(i*i); return D(i,[x*j for x in a.d])
def inv(a): return a.inv() if isinstance(a,D) else 1/a
def rhs(y):
    w,P,s,K=y; iK=inv(K); w2=w*w*iK
    if not ON[0]: return [2*K*(1-w)+P*w*(w2+2*w-1),-2*(1-K)*P-P*P*(1+2*w+w2),0*s]
    g=(w*(1+P)-K)*inv(w+K); E=g*g
    return [2*K*(1-w)+P*w*(w2+2*w-1),-2*(1-K)*P-P*P*(1+2*w+w2),E-2*s+s*s*inv(E)-2*P*s]
def taylor(x,m,dual=False):                      # Taylor series of the solution through x, m terms beyond the constant
    old=ctx.cap; ctx.cap=1
    if dual: y=[D(S([x[i]]),[S([1 if i==j else 0]) for j in range(4)]) for i in range(4)]
    else: y=[S([v]) for v in x]
    for k in range(1,m+1):
        ctx.cap=k; y[3]=y[3] if dual else S([x[3]]); f=rhs(y); ctx.cap=k+1       # a series keeps the cap of its creation: K must be rebuilt
        if dual: y=[D(S([x[i]])+f[i].v.integral(),[S([1 if i==j else 0])+f[i].d[j].integral() for j in range(4)]) for i in range(3)]+[y[3]]
        else: y=[S([x[i]])+f[i].integral() for i in range(3)]+[y[3]]
    ctx.cap=old; return y
def f0(x):
    old=ctx.cap; ctx.cap=1; r=[v[0] for v in rhs([S([v]) for v in x])]; ctx.cap=old; return r
def poly(c,h,n): r=arb(0); 
def ev(s,h,n): 
    r=arb(0)
    for k in range(n,-1,-1): r=r*h+s[k]
    return r
def step(x,h):
    H=hull(arb(0),arb(h)); B=list(x); g=f0(B); B=[x[i]+H*g[i] for i in range(3)]+[x[3]]
    for _ in range(12):
        B2=[ball(v.mid(),v.rad()*arb('1.1')+arb(2)**-60) for v in B[:3]]+[x[3]]; g=f0(B2); N=[x[i]+H*g[i] for i in range(3)]+[x[3]]
        if all(B2[i].contains(N[i]) for i in range(3)): break
        B=[hull(N[i],B2[i]) for i in range(3)]+[x[3]]
    else: return None
    B=N; m0=[ball(v.mid(),0) for v in x]; c=taylor(m0,M); R=taylor([*(hull(B[i],m0[i]) for i in range(3)),x[3]],M+1)
    # mean value form: Phi(x) in Phi_M(m0)+remainder + DPhi_h(x)(x-m0). DPhi enclosed through the variational series with remainder on B
    JB=taylorvar(B,x[3],h); out=[]
    # remainder of the Taylor polynomial at the center m0: the solution from m0 stays in B (m0 is in x)
    for i in range(3):
        v=ev(c[i],arb(h),M)+R[i][M+1]*arb(h)**(M+1)
        for j in range(4): v=v+JB[i][j]*(x[j]-m0[j])
        out.append(v)
    return out+[x[3]],B
def taylorvar(B,K,h):
    """enclosure of the derivative of the time-h map over all starting points whose orbits stay in B: V'=A(t)V, A(t) in A(B): V in I+hA+...+h^n/n! hull; use |V-I-hA|"""
    old=ctx.cap; ctx.cap=1; y=[D(S([B[i]]),[S([1 if i==j else 0]) for j in range(4)]) for i in range(3)]+[D(S([K]),[S([0]),S([0]),S([0]),S([1])])]; f=rhs(y); A=[[f[i].d[j][0] for j in range(4)] for i in range(3)]+[[arb(0)]*4]; ctx.cap=old
    # Peano-Baker: V=I+int A + int A int A+...; each entry of the n-th term lies in h^n/n! times the interval matrix product A...A
    V=[[arb(1 if i==j else 0) for j in range(4)] for i in range(4)]; T=[r[:] for r in V]; nr=max(sum(mag(a) for a in r) for r in A)
    for n in range(1,14):
        T=[[sum((A[i][k]*T[k][j] for k in range(4)),arb(0))*h/n for j in range(4)] for i in range(4)]; V=[[V[i][j]+T[i][j] for j in range(4)] for i in range(4)]
    z=nr*h; e=(z**14/arb(87178291200))*z.exp(); return [[V[i][j]+ball(0,e.upper()) for j in range(4)] for i in range(4)]
def center(K,dl,N=9):
    """enclosure of (w,P) at xi=dl"""
    q=1-K; old=ctx.cap; X=S([0,1])
    ctx.cap=N+1; w=S([0]); Y=S([0,1])
    def Udef(w,Y):                               # w=xi om, Y=xi eta as coefficient lists
        om=S([w[k+1] for k in range(N)]); et=S([Y[k+1] for k in range(N)]); return om,et
    for _ in range(2*N+4):
        om,et=Udef(w,Y); ctx.cap=N; F=2*K*(1-w)+om*(w*w/K+2*w+et-1)/et; ctx.cap=N+1; Y=(2*q*Y+1+2*w+w*w/K).integral(); w=S([0]+[F[k]/(k+2) for k in range(N)])
    a=[w[k] for k in range(N+1)]; b=[Y[k] for k in range(N+1)]; om,et=Udef(w,Y); ctx.cap=N; v=1/et; v=[v[k] for k in range(N)]
    A=Bb=arb(1)
    ctx.cap=6*N+20
    for _ in range(60):
        al,be=ball(0,A.upper()),ball(0,Bb.upper()); W=S(a+[al]); YY=S(b+[be]); OM=S(a[1:]+[al]); ET=S(b[1:]+[be]); V=S(v)
        QY=2*q*YY+1+2*W+W*W/K; U=OM*(W*W/K+2*W+ET-1); rem=1-ET*V; rem=S([0]*N+[rem[k] for k in range(N,3*N+4)])
        rng=hull(arb(0),dl); el=ev(ET,rng,N)     # range of eta on [0,dl]
        if not el>0: return None
        F=2*K*(1-W)+U*V; F2=rem*U
        nb=sum((mag(QY[k])*dl**(k-N)/(k+1) for k in range(N,2*N+3)),arb(0)); na=sum(((mag(F[k])+mag(F2[k]/el))*dl**(k-N)/(k+2) for k in range(N,6*N+15)),arb(0))
        if na<A and nb<Bb: break
        A=arb(max(float(na.upper())*1.3,float(A.mid()))); Bb=arb(max(float(nb.upper())*1.3,float(Bb.mid())))
    else: ctx.cap=old; return None
    ctx.cap=old; al,be=ball(0,A.upper()),ball(0,Bb.upper()); W=ev(S(a+[al]),dl,N) if 0 else sum((a[k]*dl**k for k in range(N+1)),arb(0))+al*dl**(N+1); Yv=sum((b[k]*dl**k for k in range(N+1)),arb(0))+be*dl**(N+1); return W,1/Yv
def crit(x,Khi):                                  # s(1+K)^2 > q^2(1+cP/2q)^(2/c), valid when w>=1; right side is increasing in q and decreasing in c
    w,P,s,K=x
    if not w>1: return False
    q=(1-K).upper(); c=(3+1/K).lower(); q=arb(q);c=arb(c); return bool(s*(1+K)**2>q*q*(1+c*arb(P.upper())/(2*q))**(2/c))
def barrier(x):                                   # w-1 < p/sqrt(D(p)), p<=p0
    w,P,s,K=x; p=P/(2*(1-K)); eps=K/(1-K)-1; eps=arb(eps.upper()); 
    if not (p<=P0 and p>0): return False
    N0=1+1/arb(K.upper()); d=(eps*(1+ETA*p)/N0)**2+p**3/Z0; return bool((w-1)/p<1/d.sqrt())
P0,ETA,Z0=arb('0.013'),arb(40),arb('0.05')
def one(a):
    lo,hi,mode=a; K=hull(arb(lo[0])/lo[1],arb(hi[0])/hi[1]); dl=arb('0.0625')
    c=center(K,dl)
    if c is None: return a,False,'center'
    x=[c[0],c[1],arb(0),K]; t=float(dl)
    ON[0]=False
    while t<9:
        h=min(.04,t/10); ON[0]=mode=='grow' and t>=TS
        if ON[0] and not (x[0]*(1+x[1])-K>0): return a,False,'S>0 lost at %.2f'%t
        r=None
        for _ in range(4):
            try: r=step(x,h)
            except Exception as e: r=None
            if r is not None and all(v.is_finite() for v in r[0]): break
            h/=2; r=None
        if r is None: return a,False,'step at %.2f'%t
        x=r[0]; t+=h
        if mode=='grow' and crit(x,hi): return a,True,t
        if mode=='bar' and barrier(x): return a,True,t
        if max(float(x[0].rad()),float(x[1].rad()))>.5: return a,False,'wide at %.2f'%t
    return a,False,'no decision'
def cover(lo,hi,mode,n0,pool,den=10**7,log=None):
    """bisect integer endpoints lo/den..hi/den until every box is decided"""
    e=[lo+(hi-lo)*i//n0 for i in range(n0+1)]; todo=[(e[i],e[i+1]) for i in range(n0)]; done=0; tm=0; mn=hi
    while todo:
        res=pool.map(one,[((a,den),(b,den),mode) for a,b in todo],1); nxt=[]
        for (a,b),r in zip(todo,res):
            if r[1]: done+=1; tm=max(tm,r[2]); mn=min(mn,b-a)
            elif b-a<8: return False,(a/den,r[2])
            else: nxt+=[(a,(a+b)//2),((a+b)//2,b)]
        todo=nxt
        if len(todo)>60000: return False,('too many',todo[0][0]/den)
    return True,dict(boxes=done,smallest=mn/den,xi_max=round(tm,2))
if __name__=='__main__':
    t0=time.time()
    print(one(((7000000,10**7),(7000100,10**7),'grow')),time.time()-t0); t0=time.time(); print(one(((5500000,10**7),(5500010,10**7),'grow')),one(((5500000,10**7),(5500010,10**7),'bar')),one(((9999000,10**7),(10**7,10**7),'grow')),time.time()-t0)
