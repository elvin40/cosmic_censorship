"""Verification on boxes of the polar certificates of pcert.py (matrices of MODES.md Section 4). usage: pver.py cert.npz ns [first last step]"""
from axver import *
from ptie import tie,IU
KA=[1,2,3,1,2,3]; JU=[(i,j) for i in range(6) for j in range(i,6)]; PAR=[(i<3)==(j<3) for i,j in JU]; CR=JU.index((2,5)); W0=(JU.index((2,2)),JU.index((5,5)))
class J:
    """(f, Tf, T^2 f, T^3 f), T=s d/ds; None = zero"""
    __slots__=('v',)
    def __init__(a,v): a.v=v
    def __mul__(a,b):
        if isinstance(b,J):
            n=min(len(a.v),len(b.v)); return J([sum((a.v[j]*b.v[k-j]*float(comb(k,j)) for j in range(1,k+1)),a.v[0]*b.v[k]) for k in range(n)])
        return J([x*b for x in a.v])
    __rmul__=__mul__
    def __add__(a,b): return J([x+y for x,y in zip(a.v,b.v)]) if isinstance(b,J) else J([a.v[0]+b]+a.v[1:])
    __radd__=__add__
    def __neg__(a): return J([-x for x in a.v])
    def __sub__(a,b): return a+(-b)
    def th(a): return J(a.v[1:])
class Row(dict):
    """linear form in the state: dict index -> J"""
    def __add__(a,b):
        o=Row(a)
        for k,v in b.items(): o[k]=o[k]+v if k in o else v
        return o
    def __mul__(a,f): return Row({k:v*f for k,v in a.items()})
    __rmul__=__mul__
    def __sub__(a,b): return a+b*(-1.)
    def th(a): return Row({k:v.th() for k,v in a.items()})
def inv(t):
    """1/f for f close to a constant on each box"""
    a=t.c[:,0,0]; u=t*(1/a); u=u+(-1.); S=const(1.,len(a)); p=const(1.,len(a)); g=(u.nrm()+u.e).sum(1).max(); assert g<.6,g; n=int(40/max(-np.log2(g+1e-9),.7))+2
    for _ in range(n): p=p*(-u); S=S+p
    S.e[:,0]+=g**(n+1)/(1-g)*1.01; return S*(1/a)
def bgp(o,c,r,z,zero):
    """q, m=q*mh, be=1-xi w2+/mu, bn=xi w4+/mu, n=bn/be as J"""
    q,m,qt=background(o,c,r,z,z.hx,zero); n=z.nc; f=lambda key,d:fieldtm(o,key,z.sgc,z.hx,r,d); im=float((1/MU).mid()); X=[inv2(c,r,n,1)*2.-1.,inv2(c,r,n,2)*2.,inv2(c,r,n,3)*4.,inv2(c,r,n,4)*12.]
    if zero: X[0]=X[0].low(1)
    pr=lambda A,B:[sum((A[j]*B[k-j]*float(comb(k,j)) for j in range(1,k+1)),A[0]*B[k]) for k in range(4)]
    b=pr(X,[-f((1,-1),d) for d in range(4)]); b=[x*(-im) for x in b]; w=pr(X,[-f((3,-1),d) for d in range(4)]); w=[x*im for x in w]
    s=ypoly(arb_poly([0,1]),arb(c),arb(r),n); s2=s*s; s3=s2*s
    if zero: b[0]=b[0].low(1); w[0]=w[0].low(1)
    tj=lambda d:J([d[0],s*d[1],s*d[1]+s2*d[2],s*d[1]+3.*(s2*d[2])+s3*d[3]])
    be=tj(b)+1.; bn=tj(w); g=inv(be.v[0]); iv=J([g])
    # derivatives of 1/be
    d1=-(g*g*be.v[1]); d2=2.*(g*g*g*be.v[1]*be.v[1])-(g*g*be.v[2]); g2=g*g; d3=-6.*(g2*g2*be.v[1]*be.v[1]*be.v[1])+6.*(g2*g*be.v[1]*be.v[2])-(g2*be.v[3])
    return tj([q[0]]+q[1:]),tj(m),be,bn,bn*J([g,d1,d2,d3]),s
class PC:
    def __init__(z,f):
        d=np.load(f,allow_pickle=True); z.L=int(d['L']); z.p0=float(d['p0']); z.nh=int(d['nh']); z.dw=int(d['dw']); z.raw=list(d['w']); z.xi=d['xi']; z.k=d['k']; z.ncell=len(z.k); z.t=tie(z.L); z.setbox(np.arange(z.ncell),1,np.zeros(z.ncell)); S=arb_poly([0,1])
        z.w=[[cpoly(c[:,j])*(S if i==CR else 1) for j in range(c.shape[1])] for i,c in enumerate(z.raw)]; z.js=[[0]+[x for h in range(1,z.nh+1) for x in (h,-h)] if p else [x for h in range(z.nh) for x in (h+.5,-(h+.5))] for p in PAR]; z.Tp=[cpoly(np.eye(11)[i])*S for i in range(11)]
    setbox=Cert.setbox
    def W(z,i,c,r,ds,dt):
        t=const(0.,z.nc)
        for j,p in zip(z.js[i],z.w[i]):
            for _ in range(ds): p=p.derivative()
            t=t+trig(j,z.sgc,z.hx,dt)*ypoly(p,c,r,z.nc)
        return t
def rows(z,o,c,r,zero):
    L=float(z.L); q,m,be,bn,n,s=bgp(o,c,r,z,zero); N=z.nc; one=J([const(1.,N)]+[const(0.,N)]*3); I=[Row({i:one}) for i in range(12)]; F,F1,F2,X,X1,X2,B,y,u,V,F3,X3=I
    dF=F1-F*be; dX=X1-X*be; sB=B*be+dF*n; sy=dF*(2.*n)-y*be-B*(4.*be)+dX*(L/2-1)+F*(4.*bn); su=u*(be+1.)+y*(.5*q); sV=V*(1.+(-1.)*be)+(B*(2+L)+X*(L*(L-2)/4))*(.5*q)-u*(2*L*be)-y*((L/4)*q)
    A=[F1-F*3.,F2-F1*2.,F3-F2,X1-X*3.,X2-X1*2.,X3-X2,sB-B*3.,sy-y*3.,su-u*3.,sV-V*3.]
    nth=J(n.v[1:]+[n.v[3]])                                          # T n ; only three entries are used
    nth=J(n.v[1:]); cF=F*(-.25*(L*q+m))+(V*((2.*be+(-1.))*n)+sV*n+V*nth-V*(bn))*.5+u*((L/2)*bn); cX=X*(-.25*m)+B*q-u*(2.*be)-y*(.5*q)
    def nxt(c_,k):
        o_=c_*float(k)+c_.th()
        for i,f in c_.items(): assert i<10; o_=o_+A[i]*f
        return Row({i:f for i,f in o_.items()})
    out=[]; 
    for c0 in (cF,cX): c1=nxt(c0,1); c2=nxt(c1,0); out.append((c0,c1,c2))
    return A,out,s
def pmat(z,o,c,r,zero):
    N=z.nc; A,cc,s=rows(z,o,c,r,zero); im=float((1/MU).mid()); ca,ra=arb(c),arb(r); Z=const(0.,N); sp=[const(1.,N)]
    for _ in range(6): sp.append(sp[-1]*s)
    M=[[None]*12 for _ in range(12)]
    def add(i,j,v):
        i,j=min(i,j),max(i,j); M[i][j]=v if M[i][j] is None else M[i][j]+v       # coefficient of z_i z_j
    YI=(1,2,10,4,5,11); W=[z.W(i,ca,ra,0,0) for i in range(21)]
    for i,(a,b) in enumerate(JU):
        w=W[i]; R=w*(1+2*z.p0-KA[a]-KA[b])-(1.-s)*z.W(i,ca,ra,1,0)+z.W(i,ca,ra,0,1)*im; add(YI[a],YI[b],R*sp[7-KA[a]-KA[b]])
        for x,y_ in ((a,b),) if a==b else ((a,b),(b,a)):                        # 2 j_a w dT_b (diagonal) or both orders
            f=w*sp[6-KA[x]-KA[y_]]*(2. if a==b else 1.)
            for i2,g in cc[y_//3][KA[y_]-1].items(): add(YI[x],i2,f*g.v[0])
    w0=[sum((trig(j,z.sgc,z.hx,0)*float(p(arb(0))) for j,p in zip(z.js[i],z.w[i])),Z) for i in W0]; K=[]
    kk=z.k[z.idx]; xi=z.xi[z.idx]; Tv=[ypoly(p,ca,ra,N) for p in z.Tp]; Td=[ypoly(p.derivative()*arb_poly([0,1]),ca,ra,N) for p in z.Tp]
    for i,(a,b) in enumerate(IU):
        v=w0[0]*float(z.t['P'][i,0])+w0[1]*float(z.t['P'][i,1])+const(xi@z.t['Nu'][i],N); v.e[:,0]+=EPS*(abs(xi)@abs(z.t['Nu'][i])); d=Z
        for q in range(11): v=v+Tv[q]*kk[:,q,i]; d=d+Td[q]*kk[:,q,i]
        K.append(v); add(a,b,d)
        for x,y_ in ((a,b),(b,a)):                                               # K_ab z_a z_b -> derivative of each factor
            for i2,g in A[x].items(): add(y_,i2,v*g.v[0])
    return M,K
def Tr(z):
    N=z.t['N']; T=np.zeros((12,12)); T[:10,0]=N[:,0]; T[:10,1]=N[:,1]
    for k,i in enumerate([i for i in range(10) if i not in (0,3)]): T[i,2+k]=1
    T[10,10]=T[11,11]=1; return T
def pcell(z,a,b):
    zero=a==0.; c=0. if zero else (a+b)/2; r=b if zero else (b-a)/2*(1+1e-12); M,_=pmat(z,getb(c),c,r,zero); N=z.nc; Z=const(0.,N); T=Tr(z)
    F=[[None]*12 for _ in range(12)]
    for i in range(12):
        for j in range(i,12): F[i][j]=F[j][i]=Z if M[i][j] is None else M[i][j]*(-1. if i==j else -.5)
    G=[[None]*12 for _ in range(12)]
    H1=[[sum((F[p][q]*float(T[p,i]) for p in range(12) if T[p,i]!=0),Z) for q in range(12)] for i in range(12)]
    for i in range(12):
        for j in range(i,12):
            g=sum((H1[i][q]*float(T[q,j]) for q in range(12) if T[q,j]!=0),Z)
            if zero:
                h=(i in (0,1,10,11))+(j in (0,1,10,11))
                if h: g=ydiv(g.low(1,1e-5),1)
                if h==1: v=abs(g.c).sum((1,2))+g.e.sum(1); g=TM(0*g.c,np.c_[v*UPF,np.zeros((N,KY-1))])
            G[i][j]=G[j][i]=g
    ok,x=pd(G,12); return x,None
def pbound(z):
    _,K=pmat(z,getb(1.),1.,1e-9,False); F=[[None]*10 for _ in range(10)]
    for v,(i,j) in zip(K,IU): F[i][j]=F[j][i]=v*(1. if i==j else .5)
    ok,x=pd(F,10); return x,None
def pweight(z,a,b):
    """Om positive definite in the variables s^(3-k) j (so Om>0 for s>0)"""
    c=(a+b)/2; r=(b-a)/2*(1+1e-12); F=[[None]*6 for _ in range(6)]
    for i,(p,q) in enumerate(JU): F[p][q]=F[q][p]=z.W(i,arb(c),arb(r),0,0)*(1. if p==q else .5)
    ok,x=pd(F,6); return x,None
def getb(c):
    fn=H+'/cache/p_%.9f.pkl'%c
    if os.path.exists(fn): return pickle.load(open(fn,'rb'))
    o=base(arb(c),(0,1,3)); pickle.dump(o,open(fn,'wb')); return o
if __name__=='__main__':
    f=sys.argv[1]; ns=int(sys.argv[2]); z=PC(f); C=cells(ns); i0,i1=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,len(C)); step=int(sys.argv[5]) if len(sys.argv)>5 else 1; t0=time.time(); out=[]; bad=0
    qb=adapt(z,1.,1.,lambda a,b:pbound(z)); print('boundary form: boxes %d failures %d margin %.5f'%(qb[0],len(qb[1]),qb[2]),flush=True); bad+=len(qb[1])
    qw=[adapt(z,a,b,lambda a,b:pweight(z,a,b)) for a,b in zip(np.linspace(0,1,41)[:-1],np.linspace(0,1,41)[1:])]; print('weight positive: boxes %d failures %d margin %.5f'%(sum(q[0] for q in qw),sum(len(q[1]) for q in qw),min(q[2] for q in qw)),flush=True); bad+=sum(len(q[1]) for q in qw)
    for k in range(i0,i1,step):
        a,b=C[k]; q=adapt(z,a,b,lambda a,b:pcell(z,a,b)); bad+=len(q[1]); out.append((a,b,q[0],q[2],q[1])); print('s [%.5f,%.5f] boxes %d failures %d smallest margin %.5f'%(a,b,q[0],len(q[1]),q[2]),q[1][:2],'%.0fs'%(time.time()-t0),flush=True)
        ok=bad==0 and i0==0 and k==len(C)-1 and step==1; json.dump(dict(cert=f,ns=ns,boundary=qb,weight=[q[1] for q in qw],cells=out,all_ok=ok),open(f+'.ver_%d_%d.json'%(i0,i1),'w'))
    print('VERIFIED ON [0,1]' if ok else 'no failures in this part' if bad==0 else 'FAILURES %d'%bad,'boxes',sum(x[2] for x in out))
