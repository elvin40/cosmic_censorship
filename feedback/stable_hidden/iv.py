"""Rigorous enclosure (outward-rounded numpy intervals) of the exterior type for boxes (al,P0), lam=1.
System (g=F-pi/2): I'=P, e=2I+2sin^2 g, P'=P sin2g/e-1+2al(1+sin^2 g+2I)   [2al cos^2 g+2al e = 2al(1+sin^2 g+2I)].
Trapped: P>0 up to a point with A<1/2-al; naked: P<0, A>1/2, with e>0, A>0 on the way. A=1-2al-2al I.
Step: Picard box, then second-order Taylor with interval remainder. Start: [0,g0] by an a priori box.
Goal: every (al,P0) with 1<=P0<=1+al (proved for the n=0 solution) is of one type, for al in the given range."""
import numpy as np, sys, json
nx=np.nextafter; INF=np.inf
dn=lambda x:nx(x,-INF); up=lambda x:nx(x,INF)
class V:
    __slots__='l','h'
    def __init__(s,l,h=None): s.l=np.asarray(l,float); s.h=s.l if h is None else np.asarray(h,float)
    def __add__(a,b): b=b if isinstance(b,V) else V(b); return V(dn(a.l+b.l),up(a.h+b.h))
    __radd__=__add__
    def __neg__(a): return V(-a.h,-a.l)
    def __sub__(a,b): return a+(-(b if isinstance(b,V) else V(b)))
    def __rsub__(a,b): return (-a)+b
    def __mul__(a,b):
        b=b if isinstance(b,V) else V(b); p=np.stack(np.broadcast_arrays(a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h)); return V(dn(p.min(0)),up(p.max(0)))
    __rmul__=__mul__
    def inv(a): return V(dn(1/a.h),up(1/a.l))          # caller guarantees a.l>0
    def __getitem__(a,i): return V(a.l[i],a.h[i])
def trig(f,a,b,crit):                                  # range of sin/cos on [a,b], libm error covered by 4e-16 -> 1e-15
    lo,hi=min(f(a),f(b)),max(f(a),f(b))
    for c,v in crit:
        if a-1e-12<=c<=b+1e-12: lo,hi=min(lo,v),max(hi,v)
    return V(lo-1e-15,hi+1e-15)
pi=np.pi
def tr(a,b):
    s2=trig(lambda x:np.sin(2*x),a,b,[(pi/4+k*pi,1.) for k in range(4)]+[(3*pi/4+k*pi,-1.) for k in range(4)])
    c2=trig(lambda x:np.cos(2*x),a,b,[(k*pi,1.) for k in range(4)]+[(pi/2+k*pi,-1.) for k in range(4)])
    S=(1.-c2)*.5; S=V(np.maximum(S.l,0),np.minimum(S.h,1)); return s2,c2,S
def rhs(I,P,al,t): s2,c2,S=t; e=2.*I+2.*S; return P*(s2*e.inv())+(-1.)+2.*al*(1.+S+2.*I),e
def classify(al,P0,h=1/1024,gmax=6.,g0=1/512):
    """al,P0: V arrays. returns +1 trapped, -1 naked, 0 undecided"""
    n=len(al.l); res=np.zeros(n,int); idx=np.arange(n)
    # a priori on [0,g0]: P in [P0-r,P0+r], r=1/64. Then I in g[P0-r,P0+r], 0<=P sin2g/e<=(P0+r)/(P0-r) (sin2g<=2g, e>=2I), S<=g^2; so |P'|<=max(1, ratio-1+2al(1+g0^2+2 g0 (P0+r))), must be < r/g0=8
    r=1/64; Pb=P0+V(-r,r); t0=V(0.,g0); ratio=V(np.zeros(n),up(up(P0.h+r)/dn(P0.l-r)))
    d=ratio-1.+2.*al*(1.+V(0.,up(g0*g0))+2.*(Pb*t0)); assert (np.maximum(abs(d.l),abs(d.h))<8).all()
    P1=P0+d*t0                                         # first enclosure on the whole of [0,g0]; refine lower side of the quotient at g0
    I=P1*g0; # at g0: use sin2g>=2g(1-2g^2/3), e<=2 P1.h g+2g^2 => quotient >= P1.l(1-2g0^2/3)/(P1.h+g0)
    qlo=dn(dn(P1.l*(1-g0*g0))/up(P1.h+g0)); qhi=up(P1.h/P1.l); d=V(qlo,qhi)-1.+2.*al*(1.+V(0.,up(g0*g0))+2.*(P1*t0))
    P=P0+d*V(float(g0)); I=P0*g0+d*V(0.,up(g0*g0/2)); g=g0   # P'(g) in d for all g<=g0, so I=P0 g0+int int
    hm=h
    while g<gmax and len(idx):
        h=min(hm,2.**np.floor(np.log2(g/16))); a,b=g,g+h      # dyadic, so b-a=h exactly
        assert b-a==h; T=tr(a,b); T0=tr(a,a)
        m=np.maximum(abs(P.l),abs(P.h))*1.2*h+20*h*h; BI,BP=V(dn(I.l-m),up(I.h+m)),V(P.l-12*h,P.h+12*h); ok=np.ones(len(idx),bool)
        for _ in range(4):
            e=2.*BI+2.*T[2]; good=e.l>0; ok&=good; e=V(np.where(good,e.l,1.),np.where(good,e.h,1.))
            f=BP*(T[0]*e.inv())+(-1.)+2.*al*(1.+T[2]+2.*BI); H=V(0.,h)
            NI,NP=I+BP*H,P+f*H
            inside=(NI.l>=BI.l)&(NI.h<=BI.h)&(NP.l>=BP.l)&(NP.h<=BP.h)
            if _==3: ok&=inside_all
            inside_all=inside if _==0 else inside_all&inside
            BI=V(np.where(inside,NI.l,BI.l),np.where(inside,NI.h,BI.h)); BP=V(np.where(inside,NP.l,BP.l),np.where(inside,NP.h,BP.h))
        # second derivative on the box
        e=2.*BI+2.*T[2]; good=e.l>0; ok&=good; e=V(np.where(good,e.l,1.),np.where(good,e.h,1.)); ie=e.inv(); q=T[0]*ie; f=BP*q+(-1.)+2.*al*(1.+T[2]+2.*BI)
        P2=f*q+BP*(2.*T[1]*ie-q*ie*(2.*(BP+T[0])))+2.*al*(T[0]+2.*BP)
        e0=2.*I+2.*T0[2]; q0=T0[0]*V(np.where(e0.l>0,e0.l,1.),np.where(e0.l>0,e0.h,1.)).inv(); ok&=e0.l>0
        # P+h(P q0 - 1 + 2al(..)) : factor P(1+h q0)
        Pn=P*(1.+h*q0)+h*((-1.)+2.*al*(1.+T0[2]+2.*I))+P2*(h*h/2); In=I+h*P+f*(h*h/2)
        I,P,g=In,Pn,b
        A=1.-2.*al-2.*al*I; Abox=1.-2.*al-2.*al*BI
        done=np.zeros(len(idx),int)
        done[ok&(P.l>0)&(A.h<dn(.5-al.h))]=1; done[ok&(P.h<0)&(A.l>.5)]=-1
        ok&=(Abox.l>0)&(P.h-P.l<.8)
        # needed on the way for "trapped": w>0 not required earlier (w may change sign), only A>0,e>0
        res[idx]=done; keep=ok&(done==0)
        idx=idx[keep]; I,P,al,=I[keep],P[keep],al[keep]
    return res
def cover(a0,a1,da,want,dP,depth=7,h=1/1024,wedge=True):
    """cover {al in [a0,a1], 1<=P0<=1+al}; bisect undecided boxes. returns list of failures"""
    na=int(np.ceil((a1-a0)/da-1e-9)); E=np.linspace(a0,a1,na+1); L=[]
    for i in range(na):
        lo,hi=1.,up(1+E[i+1]); m=int(np.ceil((hi-lo)/dP)); q=np.linspace(lo,hi,m+1); L+= [(E[i],E[i+1],q[j],q[j+1]) for j in range(m)]
    B=np.array(L); tot=0
    for d in range(depth):
        r=np.concatenate([classify(V(b[:,0],b[:,1]),V(b[:,2],b[:,3]),h) for b in np.array_split(B,max(1,len(B)//4000))]); tot+=len(B); bad=(r==-want).sum(); B=B[r!=want]
        print('  level',d,'left',len(B),'opposite type',bad,flush=True)
        if bad or not len(B): break
        am,pm=(B[:,0]+B[:,1])/2,(B[:,2]+B[:,3])/2
        B=np.concatenate([np.c_[B[:,0],am,B[:,2],pm],np.c_[am,B[:,1],B[:,2],pm],np.c_[B[:,0],am,pm,B[:,3]],np.c_[am,B[:,1],pm,B[:,3]]])
    return len(B),tot
if __name__=='__main__':
    # float control: enclosures of thin boxes contain the DOP853 values
    from fsys import ext
    al=np.array([.03,.05,.1,.2]); P0=np.array([1.01,1.02,1.04,1.07]); r=classify(V(al),V(P0)); print('thin boxes',r,[ext(p,a)[0] for a,p in zip(al,P0)])
    for w in (1e-4,3e-4,1e-3,3e-3): print(w,classify(V(al,al+w),V(P0,P0+w)))
