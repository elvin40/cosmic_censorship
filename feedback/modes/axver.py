"""Verification on boxes (tm.py) of the certificates of axcert.py; the matrices are those of MODES.md Section 2.
usage: axver.py cert.npz ns [first last]  -> cert.npz.ver.json with the margin of every s cell (minimum over the sg cells and levels)"""
from tm import *
import json,time
T4=np.array([[1,0,0,0],[3,1,0,0],[6,2,1,0],[0,0,0,1.]])
BIN=[[1,1,1,1],[0,1,2,3],[0,0,1,3],[0,0,0,1]]; IX=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
def inv2(c,r,n,p):
    """TM of (2-s)^(-p)"""
    a=np.zeros((n,KX,KY)); e=np.zeros((n,KY)); d=2-c; t=r/d
    for k in range(60):
        v=comb(k+p-1,p-1)*t**k/d**p
        if k<KY: a[:,0,k]=v; e[:,k]+=EPS*v
        else: e[:,KY-1]+=v*UPF
    e[:,KY-1]+=1e-30; return TM(a,e)
def trig(j,sgc,hx,d):
    """TM of the d-th derivative of cos(j sg) (j>=0) or sin(-j sg) (j<0)"""
    n=len(sgc); h=abs(j); a=np.zeros((n,KX,KY)); e=np.zeros((n,KY))
    if j==0:
        if d==0: a[:,0,0]=1
        return TM(a,e)
    sh=0 if j>0 else -np.pi/2
    for l in range(KX): a[:,l,0]=h**d*(h*hx)**l/factorial(l)*np.cos(h*sgc+sh+(d+l)*np.pi/2)
    e[:,0]=h**d*(h*hx)**KX/factorial(KX)*1.0001+EPS*h**d*np.exp(h*hx); return TM(a,e)
def cpoly(c):
    p=arb_poly([0]); y=arb_poly([-1,2]); a,b=arb_poly([1]),y
    for x in c: p+=a*arb(float(x)); a,b=b,2*y*b-a
    return p
class Cert:
    def __init__(z,f):
        d=np.load(f); z.L0,z.kap,z.one,z.nh,z.dk=int(d['L0']),int(d['kap']),bool(d['one']),int(d['nh']),int(d['dk']); z.p0=float(d['p0']) if not os.environ.get('P0TEST') else float(os.environ['P0TEST'])
        z.ncell=len(d['k']); z.setbox(np.arange(z.ncell),1,np.zeros(z.ncell)); z.w=[[cpoly(c[:,j]) for j in range(2*z.nh+1)] for c in d['w']]; z.k=d['k']; assert not np.isnan(z.k).any()
        z.js=[0]+[x for h in range(1,z.nh+1) for x in (h,-h)]; z.Tp=[cpoly(np.eye(z.dk+1)[i]) for i in range(z.dk+1)]
    def setbox(z,idx,sub,pos):
        """boxes in sg: cell idx, divided into sub equal parts, part number pos"""
        z.idx=np.asarray(idx); z.sub=sub; z.pos=np.asarray(pos); z.nc=len(z.idx); z.hx=np.pi/z.ncell/sub*(1+1e-12); z.sgc=2*np.pi/z.ncell*(z.idx+(z.pos+.5)/sub)
    def W(z,k,c,r,hx,ds,dt):
        t=const(0.,z.nc)
        for j,p in zip(z.js,z.w[k]):
            for _ in range(ds): p=p.derivative()
            t=t+trig(j,z.sgc,hx,dt)*ypoly(p,c,r,z.nc)
        return t
    def w30(z,hx): t=const(0.,z.nc); return sum((trig(j,z.sgc,hx,0)*float(p(arb(0))) for j,p in zip(z.js,z.w[0])),t)
    def free(z,c,r):
        """(power of x, index, value, derivative)"""
        S=arb_poly([0,1]); FREE=[(0,j,1) for j in range(6)]+[(1,j,1) for j in (0,1,3)]+[(2,0,2)]; K=z.k[z.idx][:,:-1].reshape(z.nc,z.dk+1,10); o=[]
        for n,(j,ix,e) in enumerate(FREE):
            e=3 if j==2 and not z.one else e
            v=const(0.,z.nc); d=const(0.,z.nc)
            for i,p in enumerate(z.Tp): q=p*S**e; v=v+ypoly(q,c,r,z.nc)*K[:,i,n]; d=d+ypoly(q.derivative(),c,r,z.nc)*K[:,i,n]
            o.append((j,ix,v,d))
        k01=z.k[z.idx][:,-1]; Z=const(0.,z.nc)
        for ix,f in ((1,1.),(0,-1.5)): o.append((1,ix,const(k01*f,z.nc),Z))
        o.append((1,3,const(k01,z.nc)*(1/6.),Z)); o[-1]=(1,3,-o[-1][2],Z); return o
def background(o,c,r,z,hx,zero):
    """derivatives 0..3 in s of q=4h^2 and m=4(h^2-b1 b2)"""
    n=z.nc; f=lambda key,d:fieldtm(o,key,z.sgc,hx,r,d); im=float((1/MU).mid())
    X=[inv2(c,r,n,1)*2.-1.,inv2(c,r,n,2)*2.,inv2(c,r,n,3)*4.,inv2(c,r,n,4)*12.]                      # xi and derivatives
    if zero: X[0]=X[0].low(1)
    a,b,bp=[f((0,1),d) for d in range(4)],[f((1,1),d) for d in range(4)],[-f((1,-1),d) for d in range(4)]; g=[(x-y-w)*(im/2) for x,y,w in zip(a,b,bp)]
    if zero: g[0]=g[0].low(1)
    pr=lambda A,B:[sum((A[j]*B[k-j]*float(comb(k,j)) for j in range(1,k+1)),A[0]*B[k]) for k in range(4)]
    h=pr(X,g); b1=pr(X,[-x*im for x in b]); b2=pr(X,[-x*im for x in bp])
    if zero: h[0]=h[0].low(2); h[1]=h[1].low(1); b1[0]=b1[0].low(1); b2[0]=b2[0].low(1)
    hh=pr(h,h); bb=pr(b1,b2); qt=[4.*(2.*x+y) for x,y in zip(h,hh)]; m=[y-4.*(u+v+w) for y,u,v,w in zip(qt,b1,b2,bb)]
    if zero: m[0]=m[0].low(2); m[1]=m[1].low(1); 
    return [qt[0]+4.]+qt[1:],m,qt
class Pair:
    """function v with s v'"""
    __slots__=('v','d')
    def __init__(a,v,d): a.v,a.d=v,d
    def __mul__(a,b): return Pair(a.v*b.v,a.v*b.d+a.d*b.v) if isinstance(b,Pair) else Pair(a.v*b,a.d*b)
    __rmul__=__mul__
def matrices(z,o,c,r,hx,zero=False,bdry=False):
    n=z.nc; s=ypoly(arb_poly([0,1]),arb(c),arb(r),n); q,m,_=background(o,c,r,z,hx,zero); A=[{} for _ in range(4)]; K=[{} for _ in range(4)]; ca,ra=arb(c),arb(r)
    W=[z.W(k,ca,ra,hx,0,0) for k in range(3)]; Wd=[z.W(k,ca,ra,hx,1,0) for k in range(3)]; Wt=[z.W(k,ca,ra,hx,0,1) for k in range(3)]; w30=z.w30(hx); im=float((1/MU).mid())
    sp=[const(1.,n)]; 
    for _ in range(7): sp.append(sp[-1]*s)
    def add(j,i,k,v): key=(min(i,k),max(i,k)); A[j][key]=A[j][key]+v if key in A[j] else v
    def null(j,ix,f):
        p,t=IX[ix]; add(j,p,t,f.d+f.v*float(p+t-6)); add(j,p+1,t,f.v); add(j,p,t+1,f.v); K[j][ix]=K[j][ix]+f.v if ix in K[j] else f.v
    S=lambda k:Pair(sp[k],sp[k]*float(k)); w=[Pair(a,s*b) for a,b in zip(W,Wd)]
    for x,cc,sh in ((q,float(z.L0),1),(m,float(z.kap),0)):
        if cc==0: continue
        x0=Pair(x[0],s*x[1]); x1=Pair(s*x[1]-2.*x[0],sp[2]*x[2]-s*x[1]); x2=Pair(sp[2]*x[2]-4.*(s*x[1])+6.*x[0],sp[3]*x[3]-2.*(sp[2]*x[2])+2.*(s*x[1]))
        for k in range(3):
            j=k+sh
            if k==0:
                f0,f1,f2=x0*w[0],x1*w[0],x2*w[0]; add(j,3,2,f0.v*(-cc/2)); add(j,3,1,f1.v*(-cc)); add(j,3,0,f2.v*(-cc/2)); null(j,5,f0*(cc/4)); null(j,4,f1*cc); null(j,2,f2*(cc/2))
            if k==1: f0,f1=S(2)*x0*w[1],S(2)*x1*w[1]; add(j,2,0,f1.v*(-cc/2)); add(j,2,1,f0.v*(-cc/2)); null(j,3,f0*(cc/4)); null(j,1,f1*(cc/2))
            if k==2: f0=S(4)*x0*w[2]; add(j,1,0,f0.v*(-cc/2)); null(j,0,f0*(cc/4))
    for k,kk in ((0,3),(1,2),(2,1)): add(k,kk,kk,sp[7-2*kk]*(W[k]*(1+2*z.p0-2*kk)-(1.-s)*Wd[k]+Wt[k]*im))
    Z=const(0.,n)
    for ix,v in ((0,-48.*z.L0),(3,10.*z.L0)): null(1,ix,Pair(w30*v,Z))
    if not z.one: w20=sum((trig(j,z.sgc,hx,0)*float(p(arb(0))) for j,p in zip(z.js,z.w[1])),const(0.,n)); null(2,0,Pair(6.*z.L0*w20*sp[2],12.*z.L0*w20*sp[2]))
    for j,ix,v,d in z.free(ca,ra): null(j,ix,Pair(v,s*d))
    lev=[]
    for t in ((0,) if z.one else range(4)):
        src=K if bdry else A; keys=sorted({k for j in range(t,4) for k in src[j]}); nn=[4,3,2,1][t]; M={}
        for key in keys:
            v=None
            for j in range(t,4):
                if key in src[j]: u=src[j][key]*float(BIN[t][j]); v=u if v is None else v+u
            M[key]=v
        lev.append((t,M))
    return lev,n
def full(M,n,N,sign,off=.5):
    Z=const(0.,N); return [[(M.get((i,j),Z)*(sign*(1. if i==j else off))) for j in range(n)] for i in range(n)]
def ydiv(t,k):
    assert (t.c[:,:,:k]==0).all() and (t.e[:,:k]==0).all(); c=np.zeros_like(t.c); e=np.zeros_like(t.e); c[:,:,:KY-k]=t.c[:,:,k:]; e[:,:KY-k]=t.e[:,k:]; return TM(c,e)
def verify_cell(z,o,a,b):
    zero=a==0.; c=0. if zero else (a+b)/2; r=b if zero else (b-a)/2*(1+1e-12); lev,N=matrices(z,o,c,r,z.hx,zero); mg=np.full(N,np.inf); info=[]
    for t,M in lev:
        n=[4,3,2,1][t]; F=full(M,n,N,-1.); 
        for i in range(n):                                                              # symmetric fill
            for j in range(i): F[i][j]=F[j][i]
        if t<2:                                                                         # coordinates z=T(e,y1,y2,z3)
            T=T4[:n,:n]; Z=const(0.,N); G=[[Z]*n for _ in range(n)]
            for i in range(n):
                for j in range(i,n):
                    G[i][j]=sum((F[p][q]*float(T[p,i]*T[q,j]) for p in range(n) for q in range(n) if T[p,i]*T[q,j]),Z)
            if zero:
                for i in range(n):
                    for j in range(i,n):
                        h=(i in (0,3))+(j in (0,3))
                        if h: G[i][j]=ydiv(G[i][j].low(1),1)
                        if h==1: g=G[i][j]; v=abs(g.c).sum((1,2))+g.e.sum(1); G[i][j]=TM(0*g.c,np.c_[v*UPF,np.zeros((N,KY-1))])
        elif t==2:                                                                      # F=s^2 is the null direction: z=(e/sqrt(s),2e/sqrt(s)+y), after division by s^2
            g00=F[0][0]+4.*F[0][1]+4.*F[1][1]; g01=F[0][1]+2.*F[1][1]; g11=F[1][1]
            if zero:
                g00,g01,g11=ydiv(g00.low(3),3),ydiv(g01.low(3),3),ydiv(g11.low(2),2); u=abs(g01.c).sum((1,2))+g01.e.sum(1); g01=TM(0*g01.c,np.c_[u*UPF,np.zeros((N,KY-1))])
            G=[[g00,g01],[g01,g11]]
        elif zero: k=4; G=[[ydiv(F[i][j].low(k),k) if j>=i else None for j in range(n)] for i in range(n)]
        else: G=F
        for i in range(n):
            for j in range(i): G[i][j]=G[j][i]
        ok,x=pd(G,n); info.append(round(float(x.min()),4)); mg=np.minimum(mg,x)
    return mg,info
def verify_boundary(z):
    o=getbase(1.); lev,N=matrices(z,o,1.,1e-9,z.hx,False,True); mg=np.full(N,np.inf); info=[]
    for t,M in lev:
        n=[3,3,2,1][t]; K={IX[ix]:v for ix,v in M.items()}; F=full(K,n,N,1.)
        for i in range(n):
            for j in range(i): F[i][j]=F[j][i]
        ok,x=pd(F,n); info.append(round(float(x.min()),4)); mg=np.minimum(mg,x)
    return mg,info
def cells(ns): e=[0.]+[1e-6*1.5**k for k in range(23)]+[float(x) for x in np.linspace(0,1,ns+1) if x>.0101]; return list(zip(e[:-1],e[1:]))
def getbase(c):
    fn=H+'/cache/b_%.9f.pkl'%c
    if os.path.exists(fn): return pickle.load(open(fn,'rb'))
    o=base(arb(c)); os.makedirs(H+'/cache',exist_ok=True); pickle.dump(o,open(fn,'wb')); return o
def adapt(z,a,b,fun,depth=0,idx=None,maxsub=16,maxdepth=7):
    """subdivide in sg, then in s; returns (number of boxes, list of failures, smallest margin)"""
    idx=np.arange(z.ncell) if idx is None else idx; sub=1; pos=np.zeros(len(idx)); nb=0; mn=9.
    while len(idx):
        z.setbox(idx,sub,pos); mg,info=fun(a,b); nb+=len(idx); g=mg>0; mn=min([mn]+list(mg[g])); idx,pos=idx[~g],pos[~g]
        if not len(idx): return nb,[],mn
        if sub>=maxsub: break
        sub*=2; idx,pos=np.repeat(idx,2),np.c_[2*pos,2*pos+1].ravel()
    if depth<maxdepth and b>a:
        F=[]; u=np.unique(idx)
        for x,y in ((a,(a+b)/2),((a+b)/2,b)): q=adapt(z,x,y,fun,depth+1,u,maxsub,maxdepth); nb+=q[0]; F+=q[1]; mn=min(mn,q[2])
        return nb,F,mn
    return nb,[(int(i),float(p),sub,a,b) for i,p in zip(idx,pos)],mn
if __name__=='__main__':
    f=sys.argv[1]; ns=int(sys.argv[2]); z=Cert(f); C=cells(ns); i0,i1=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,len(C)); step=int(sys.argv[5]) if len(sys.argv)>5 else 1; t0=time.time(); out=[]; bad=0; tot=0
    qb=adapt(z,1.,1.,lambda a,b:verify_boundary(z)); print('boundary form at the cone: boxes %d failures %d margin %.4f'%(qb[0],len(qb[1]),qb[2]),qb[1][:3],flush=True); bad+=len(qb[1])
    def wpos(a,b):
        m=np.full(z.nc,9.)
        for k in range(3): v=z.W(k,arb((a+b)/2),arb((b-a)/2*(1+1e-12)),z.hx,0,0); m=np.minimum(m,2*v.c[:,0,0]-abs(v.c).sum((1,2))-v.e.sum(1))
        return m,None
    qw=[adapt(z,x,x+1/32,wpos) for x in np.arange(32)/32]; print('weights positive: boxes %d failures %d smallest value %.4f'%(sum(q[0] for q in qw),sum(len(q[1]) for q in qw),min(q[2] for q in qw)),flush=True); bad+=sum(len(q[1]) for q in qw)
    fun=lambda a,b:verify_cell(z,getbase(0. if a==0 else (a+b)/2),a,b)
    for k in range(i0,i1,step):
        a,b=C[k]; q=adapt(z,a,b,fun); bad+=len(q[1]); tot+=q[0]; out.append((a,b,q[0],q[2],q[1])); print('s [%.4f,%.4f] boxes %d failures %d smallest margin %.4f'%(a,b,q[0],len(q[1]),q[2]),q[1][:2],'%.0fs'%(time.time()-t0),flush=True)
    ok=bad==0 and i0==0 and i1==len(C) and step==1; json.dump(dict(cert=f,ns=ns,boundary=qb,cells=out,all_ok=ok,boxes=tot),open(f+'.ver.json','w')); print('VERIFIED ON [0,1]' if ok else 'no failures in this part' if bad==0 else 'FAILURES %d'%bad,'boxes',tot)
