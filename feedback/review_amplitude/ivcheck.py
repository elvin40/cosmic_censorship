"""Independent certificate on random boxes. Library: mpmath iv (outward rounding), 90 bits. No code from cert.py.
Center: truncated exact-order Taylor polynomial (order-by-order recursion) + remainder set, checked as a self-map.
Step: Taylor order 14 at the midpoint + Lagrange term on an a priori box + interval derivative matrix (mean value form).
Different from cert.py: library, hand-written derivative matrix, recursion, start xi=1/20, steps."""
import sys,random,time,os; from multiprocessing import Pool
from mpmath import iv,mpf,mp
iv.prec=90; mp.prec=90; I=iv.mpf; M=14
def hull(a,b): return I([min(a.a,b.a),max(a.b,b.b)])
def mag(x): return I(max(abs(x.a),abs(x.b)))
def sym(r): return I([-r.b,r.b])
def mid(x): return I((mpf(x.a)+mpf(x.b))/2)
def inside(a,b): return bool(b.a<=a.a and a.b<=b.b)
def conv(a,b,k): return sum((a[j]*b[k-j] for j in range(k+1)),I(0))
def tay(x,K,n,on):
    """normalized Taylor coefficients 0..n of w'=2K(1-w)+wPF, P'=-2(1-K)P-P^2 Q, s'=E-2s+s^2/E-2sP; F=w^2/K+2w-1, Q=1+2w+w^2/K, E=((w(1+P)-K)/(w+K))^2"""
    w,P,s=[x[0]],[x[1]],[x[2]]; q=1-K; w2=[];P2=[];wP=[];F=[];Q=[];g=[];E=[];iE=[];s2=[]
    for k in range(n):
        w2.append(conv(w,w,k)); P2.append(conv(P,P,k)); wP.append(conv(w,P,k)); Q.append(w2[k]/K+2*w[k]+(k==0)); F.append(Q[k]-2*(k==0))
        dw=2*K*((k==0)-w[k])+conv(wP,F,k); dP=-2*q*P[k]-conv(P2,Q,k); ds=I(0)
        if on:
            num=w[k]+wP[k]-(K if k==0 else 0); g.append((num-sum((w[j]*g[k-j] for j in range(1,k+1)),I(0)))/(w[0]+K)); E.append(conv(g,g,k)); iE.append(1/E[0] if k==0 else -sum((E[j]*iE[k-j] for j in range(1,k+1)),I(0))/E[0])
            s2.append(conv(s,s,k)); ds=E[k]-2*s[k]+conv(s2,iE,k)-2*conv(s,P,k)
        w.append(dw/(k+1)); P.append(dP/(k+1)); s.append(ds/(k+1))
    return w,P,s
def jac(x,K,on):
    """hand derivative of the right side with respect to (w,P,s,K)"""
    w,P,s=x; F=w*w/K+2*w-1; Q=F+2; J=[[I(0)]*4 for _ in range(4)]
    J[0]=[-2*K+P*(3*w*w/K+4*w-1),w*F,I(0),2*(1-w)-P*w**3/K**2]; J[1]=[-P*P*(2+2*w/K),-2*(1-K)-2*P*Q,I(0),2*P+(P*w/K)**2]
    if on:
        a=w+K; g=(w*(1+P)-K)/a; E=g*g; r=1-s*s/(E*E); gw=((1+P)-g)/a; gP=w/a; gK=(-1-g)/a
        J[2]=[r*2*g*gw,r*2*g*gP-2*s,-2+2*s/E-2*P,r*2*g*gK]
    return J
def step(x,K,h,on):
    H=I([0,h]); h=I(h); f=lambda B:[c[1] for c in tay(B,K,1,on)]; g=f(x); B=[x[i]+H*g[i] for i in range(3)]
    for _ in range(14):
        B2=[I([b.a,b.b])+sym(I(b.delta)/8+I(2)**-70) for b in B]; g=f(B2); N=[x[i]+H*g[i] for i in range(3)]
        if all(inside(N[i],B2[i]) for i in range(3)): break
        B=[hull(N[i],B2[i]) for i in range(3)]
    else: return None
    m=[mid(v) for v in x]; Km=mid(K); c=tay(m,Km,M,on); R=tay([hull(N[i],m[i]) for i in range(3)],K,M+1,on); A=jac(N,K,on)
    V=[[I(int(i==j)) for j in range(4)] for i in range(4)]; T=[r[:] for r in V]; z=max((sum((mag(a) for a in r),I(0)) for r in A),key=lambda t:t.b)*h
    for n in range(1,17): T=[[sum((A[i][k]*T[k][j] for k in range(4)),I(0))*h/n for j in range(4)] for i in range(4)]; V=[[V[i][j]+T[i][j] for j in range(4)] for i in range(4)]
    e=sym(z**17/iv.factorial(17)*iv.exp(z)); D=[x[i]-m[i] for i in range(3)]+[K-Km]; out=[]
    for i in range(3):
        v=R[i][M+1]
        for k in range(M,-1,-1): v=v*h+c[i][k]
        out.append(v+sum(((V[i][j]+e)*D[j] for j in range(4)),I(0)))
    return out
def center(K,d,N=10):
    """w=sum a_k xi^k + al xi^(N+1), Y likewise; (xi w)'/xi = 2K(1-w)+om*(w^2/K+2w+et-1)/et =: F, Y'=2qY+Q. Order-by-order: Y_{k+1} from w_k,Y_k, then w_{k+1} from F_k."""
    q=1-K; a=[I(0)]; b=[I(0)]
    def pm(x,y,n): return [sum((x[j]*y[k-j] for j in range(max(0,k-len(y)+1),min(k,len(x)-1)+1)),I(0)) for k in range(n)]
    et=[];om=[];v=[]
    for k in range(N):
        w2k=conv(a,a,k); b.append((2*q*b[k]+(k==0)+2*a[k]+w2k/K)/(k+1)); et.append(b[k+1]); v.append(1/et[0] if k==0 else -sum((et[j]*v[k-j] for j in range(1,k+1)),I(0))/et[0])
        u=[conv(a,a,j)/K+2*a[j]+et[j]-(j==0) for j in range(k+1)]; u[0]=I(0)                       # et_0=1 exactly, so u_0=0 and F_k does not need om_k
        uv=pm(u,v,k+1); F=2*K*((k==0)-a[k])+sum((om[j]*uv[k-j] for j in range(k)),I(0)); a.append(F/(k+2)); om.append(a[k+1])
    A=B=I(1); X=I([0,d]); L=5*N+8
    for _ in range(80):
        al,be=sym(A),sym(B); W=a+[al]; Yy=b+[be]; O=a[1:]+[al]; Et=b[1:]+[be]; Q=[c/K for c in pm(W,W,L)]
        for k in range(N+2): Q[k]+=2*W[k]
        U=Q[:]
        for k in range(N+1): U[k]+=Et[k]
        U[0]-=1; Q[0]+=1
        for k in range(N+2): Q[k]+=2*q*Yy[k]
        OU=pm(O,U,L); rem=[-c for c in pm(Et,v,L)]; rem[0]+=1; rem=[I(0)]*N+rem[N:]                # coefficients below N vanish because v inverts et to order N
        el=I(0)
        for c in reversed(Et): el=el*X+c
        if not el.a>0: return None
        F=pm(OU,v,L); F2=pm(rem,OU,L); 
        for k in range(N+2): F[k]-=2*K*W[k]
        nb=sum((mag(Q[k])*I(d)**(k-N)/(k+1) for k in range(N,L)),I(0)); na=sum(((mag(F[k])+mag(F2[k]/el))*I(d)**(k-N)/(k+2) for k in range(N,L)),I(0))
        if na.b<=A.b and nb.b<=B.b: break
        A=I(max(na.b*mpf(1.25),A.b)); B=I(max(nb.b*mpf(1.25),B.b))
    else: return None
    p=lambda c,r:sum((c[k]*I(d)**k for k in range(N+1)),I(0))+sym(r)*I(d)**(N+1)
    return p(a,A),p(b,B)
def crit(x,K):
    w,P,s=x
    if not w.a>1: return False
    q=I((1-K).b); c=I((3+1/K).a); return (s*(1+K)**2).a>(q*q*iv.exp(2/c*iv.log(1+c*I(P.b)/(2*q)))).b
def bar(x,K):
    w,P,s=x; p=P/(2*(1-K)); eps=I((K/(1-K)-1).b); N0=1+1/I(K.b)
    return p.b<=mpf(13)/1000 and ((w-1)/p).a>-1e9 and ((w-1)/p).b<(1/iv.sqrt((eps*(1+40*p)/N0)**2+20*p**3)).a
def one(a):
    lo,hi,den,mode=a; K=I([(I(lo)/den).a,(I(hi)/den).b]); d=mpf(1)/20; t0=time.time(); c=center(K,d)
    if c is None: return a,False,'center',0
    x=[c[0],1/c[1],I(0)]; t=d
    while t<9:
        h=min(mpf(3)/64,t/9); on=mode=='grow' and t>=.4; r=None
        for _ in range(7):
            try: r=step(x,K,h,on)
            except Exception: r=None
            if r and all(mp.isfinite(v.a) and mp.isfinite(v.b) for v in r): break
            h/=2; r=None
        if not r: return a,False,'step at %.2f'%float(t),time.time()-t0
        x=r; t+=h
        if (crit if mode=='grow' else bar)(x,K): return a,True,round(float(t),3),round(time.time()-t0,1)
        if x[0].delta>.5: return a,False,'wide at %.2f'%float(t),time.time()-t0
    return a,False,'no decision',time.time()-t0
def boxes():
    """the actual boxes of the author's cover, sampled at random, seed 1"""
    rng=random.Random(1); out=[]
    for lo,hi,n,m in ((5500000,5550000,1024,5),(5550000,5700000,1024,5),(5700000,6000000,512,4),(6000000,7000000,512,4),(7000000,9000000,256,4),(9000000,10000000,64,3)):
        for i in sorted(rng.sample(range(n-(hi==10**7)),m)): out.append((lo+(hi-lo)*i//n,lo+(hi-lo)*(i+1)//n,10**7,'grow'))
    out.append((9984375,10**7,10**7,'grow'))                                                        # last box, contains K=1
    for i in sorted(rng.sample(range(64),4)): out.append((5000000+500000*i//64,5000000+500000*(i+1)//64,10**7,'bar'))
    return out+[(3333333,3333334,10**7,'grow'),(5000000,5000001,10**7,'grow'),(5345000,5345001,10**7,'grow'),(53470000,53470001,10**8,'grow'),(5761319,5761320,10**7,'bar')]
if __name__=='__main__':
    f='ivcheck.log'; done=open(f).read() if os.path.exists(f) else ''
    with Pool(8) as P:
        for r in P.imap(one,[b for b in boxes() if str(b) not in done]): print(*r,flush=True); open(f,'a').write(' '.join(map(str,r))+'\n')
