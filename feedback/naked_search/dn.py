"""Double-null evolution, spherically symmetric Einstein + F massless scalar fields (F=2: complex field), Ric = 2 sum dphi_a dphi_a. Same scheme as ../refcode/ref.py
(center on u=v, label = initial radius, RK4 over two cells, 4-point quadrature, constraint c = r_x/k-(1-2m/r) as monitor), without Taylor series, with F fields and restart from any cone.
Depth D = (1/2) log max of 2 sum(phi_tau)^2 at the center over all cones before the first cone with a trapped sphere. D = infinity <=> visible (not enclosed) blow-up at the center."""
import numpy as np,numba as nb
O=dict(cache=True,error_model='numpy')
REG,TRAP,UNR=0,1,2
@nb.njit(**O)
def cum(g,o,i,n,van):
    L=n-i;o[i]=0.
    if L>=4:
        o[i+1]=(9*g[i]+19*g[i+1]-5*g[i+2]+g[i+3])/24
        for j in range(i+1,n-2): o[j+1]=o[j]+(13*(g[j]+g[j+1])-g[j-1]-g[j+2])/24
        o[n-1]=o[n-2]+(9*g[n-1]+19*g[n-2]-5*g[n-3]+g[n-4])/24
    elif L==3:
        if van==2: a=(8*g[i+1]-g[i+2])/4;b=(g[i+2]-4*g[i+1])/4;o[i+1]=a/3+b/4;o[i+2]=8*a/3+4*b
        else: o[i+1]=(5*g[i]+8*g[i+1]-g[i+2])/12;o[i+2]=(g[i]+4*g[i+1]+g[i+2])/3
    elif L==2: o[i+1]=(g[i+1]/3 if van==2 else (g[i]+g[i+1])/2)
@nb.njit(**O)
def rhs(R0,Y,i,n,dY,W,p,q):
    """Y rows: D,k,X_1..X_F; W rows: 0 r_x,1 r,2 m,3 r_u, 4-6 work; p = phi, q = phi_x"""
    F=Y.shape[0]-2;l,r,ms,nu,a,b,w=W[0],W[1],W[2],W[3],W[4],W[5],W[6];k=Y[1]
    for j in range(i,n): l[j]=Y[0,j]+R0[j];b[j]=0.;dY[1,j]=0.
    cum(l,r,i,n,0)
    for f in range(F):
        X=Y[2+f];cum(X,a,i,n,0);p[f,i]=X[i]/l[i];q[f,i]=0.
        for j in range(i+1,n): p[f,j]=a[j]/r[j];t=X[j]-l[j]*p[f,j];q[f,j]=t/r[j];b[j]+=t*t/(2*k[j])
        L=n-i;g=q[f]
        if L>=5: g[i]=4*g[i+1]-6*g[i+2]+4*g[i+3]-g[i+4]
        elif L==4: g[i]=3*g[i+1]-3*g[i+2]+g[i+3]
        elif L==3: g[i]=2*g[i+1]-g[i+2]
        elif L==2: g[i]=g[i+1]
    cum(b,ms,i,n,2);w[i]=0.
    for j in range(i+1,n): w[j]=2*ms[j]*k[j]/(r[j]*r[j])
    cum(w,a,i,n,1)
    for j in range(i,n): nu[j]=-l[i]*np.exp(a[j]);dY[0,j]=w[j]*nu[j]
    for f in range(F):
        for j in range(i,n): dY[2+f,j]=dY[0,j]*p[f,j];b[j]=q[f,j]*nu[j]
        cum(b,a,i,n,0)
        for j in range(i+1,n): dY[1,j]+=a[j]*a[j]*k[j]/(r[j]*nu[j])
@nb.njit(**O)
def cone_k(l,Y,i,n):
    """k from the outgoing constraint on cone i (free data r_x=l, X)"""
    N=len(l);r=np.zeros(N);a=np.zeros(N);s=np.zeros(N);g=np.zeros(N);cum(l,r,i,n,0)
    for f in range(2,Y.shape[0]):
        cum(Y[f],a,i,n,0)
        for j in range(i+1,n): t=Y[f,j]-l[j]*a[j]/r[j];s[j]+=t*t/(l[j]*r[j])
    cum(s,a,i,n,1)
    for j in range(i,n): g[j]=np.exp(a[j])*l[j]
    cum(g,a,i,n,0);Y[1,i]=l[i]
    for j in range(i+1,n): Y[1,j]=g[j]*r[j]/a[j]
@nb.njit(**O)
def run(R0,Y0,i0,n0,jump,jmin,pert,snap):
    """from cone i0 (even). C[cone//2]: 0 r_x center,1.. see code. returns C,PH(center fields),status,cone of first trapped sphere,ray,r there,last cone,n, snapshot(D,k,X) at cone snap"""
    F=Y0.shape[0]-2;N=len(R0);C=np.full((N//2+1,6),np.nan);PH=np.full((N//2+1,F),np.nan);n=n0;Y=Y0.copy();SN=Y0.copy();sn=n0
    if i0>0 or Y[1,0]<=0:
        l=np.zeros(N)
        for j in range(i0,n):
            for f in range(F): Y[2+f,j]*=1+pert
            l[j]=R0[j]+Y[0,j]
        cone_k(l,Y,i0,n)
    e=np.zeros((4,2+F,N));P=np.zeros_like(Y);W=np.zeros((7,N));V=np.zeros((7,N));p=np.zeros((F,N));q=np.zeros((F,N));p2=np.zeros((F,N));q2=np.zeros((F,N));rm=np.zeros(N)
    for i in range(i0,N,2):
        if i>=n: return C,PH,2,-1,-1,0.,i-2,n,SN,sn
        if i==snap: SN[:]=Y;sn=n
        h=i//2;rhs(R0,Y,i,n,e[0],W,p,q);l=W[0];r=W[1];ms=W[2];k=Y[1];C[h,0]=l[i]
        s=0.
        for f in range(F): PH[h,f]=p[f,i];s+=(q[f,i]/l[i])**2
        C[h,1]=2*s;ca=0.;mm=0.;im=i;jt=-1;pm=0.
        for j in range(i+1): pm=max(pm,rm[j])
        for j in range(i+1,n):
            y=1-2*ms[j]/r[j];x=abs(l[j]/k[j]-y)
            if not x<=ca: ca=x
            if not x<=rm[j]: rm[j]=x
            if not rm[j]<=pm: pm=rm[j]
            if 1-y>mm: mm=1-y;im=j
            if jt<0 and j>=i+jmin and l[j]/k[j]<-.02 and y<-.02 and pm<.01: jt=j
        C[h,2]=ca;C[h,3]=mm;C[h,4]=r[im];C[h,5]=n
        if not (l[i]>0) or not np.isfinite(ca): return C,PH,2,-1,-1,0.,i-2,n,SN,sn
        if jt>0: return C,PH,1,i,jt,r[jt],i,n,SN,sn
        if i+2>N-1: return C,PH,0,-1,-1,0.,i,n,SN,sn
        for s_ in range(1,4):
            ii=i+(1 if s_<3 else 2);d=2. if s_==3 else 1.
            for c in range(2+F):
                for j in range(ii,n): P[c,j]=Y[c,j]+d*e[s_-1,c,j]
            rhs(R0,P,ii,n,e[s_],V,p2,q2)
        nn=n
        for j in range(i+2,n):
            k1=k[j]+(e[0,1,j]+2*e[1,1,j]+2*e[2,1,j]+e[3,1,j])/3;dl=(e[0,0,j]+2*e[1,0,j]+2*e[2,0,j]+e[3,0,j])/3
            if not (k1>0 and abs(np.log(k1/k[j]))<jump and abs(np.log(V[3,j]/W[3,j]))<jump and abs(dl)<jump*k[j]): nn=j;break
        n=nn
        if n<i+4 and n<N: return C,PH,2,-1,-1,0.,i,n,SN,sn
        for c in range(2+F):
            for j in range(i+2,n): Y[c,j]+=(e[0,c,j]+2*e[1,c,j]+2*e[2,c,j]+e[3,c,j])/3
    return C,PH,0,-1,-1,0.,N-1,n,SN,sn
@nb.njit(**O)
def grid(R,N,c,eps,f,c2,e2,f2):
    """fraction f of rays clustered at c (core eps), f2 at c2 (core e2), rest uniform: v, dv/dx"""
    A=np.arcsinh(c/eps);B=np.arcsinh((R-c)/eps)+A;v=np.empty(N);m=0.;A2=np.arcsinh(c2/e2);B2=np.arcsinh((R-c2)/e2)+A2;u=1-f-f2
    for j in range(N):
        x=j/(N-1);hi=R*1.;lo=m
        for _ in range(200):
            m=(lo+hi)/2
            if m<=lo or m>=hi: break
            if u*m/R+f2*(np.arcsinh((m-c2)/e2)+A2)/B2+f*(np.arcsinh((m-c)/eps)+A)/B<x: lo=m
            else: hi=m
        v[j]=m
    v[0]=0;v[-1]=R
    return v,1/(u/R+f2/B2/np.sqrt((v-c2)**2+e2**2)+f/B/np.sqrt((v-c)**2+eps**2))/(N-1)
def go(fun,g,i0=0,Y0=None,n0=None,pert=0.,snap=-1,jump=.7,jmin=12):
    v,vp=g;N=len(v)
    if Y0 is None: h=np.atleast_2d(fun(v));Y0=np.zeros((2+len(h),N));Y0[2:]=h*vp;n0=N
    return run(vp,Y0,i0,n0,jump,jmin,pert,snap)
def depth(fun,R=8.,N=801,start=None,info=False):
    """class, D, focus label V, ... ; grids are clustered again and again at the center of largest curvature / of blow-up, until class and D repeat"""
    g=gridfor(R,N,*start) if start else (np.linspace(0,R,N),np.full(N,R/(N-1)));old=None;c=e=None
    o=dict(cls=UNR,D=np.nan,V=0.,it=0,R=R,e=.1)
    for it in range(14):
        C,PH,st,i,j,rt,last,n,_,_=go(fun,g);v=g[0];h=max(last,0)//2+1;q=C[:h,1]
        if it and h<4: g=gridfor(R,N,c,max(e*.2,1e-13));e*=.2;old=None;continue        # grid too coarse outside its core: next grid, same center
        if h<3 or not np.isfinite(q[:h-1]).any():                 # overflow on the first cones: shorten the domain (causally exact)
            if R>1.: r=depth(fun,R/2,N,start,info)
            if R>1. and r['cls']==TRAP: return r
            return dict(cls=3,D=np.nan,V=0.,it=it,R=R,e=0.)        # 3 = mass function overflows on the first cone: very strong data, not evaluated
        m=int(np.nanargmax(q));Dv=.5*np.log(q[m]+1e-300);bad=st==REG and np.nanmax(C[:h,2])>.01
        o=dict(cls=UNR if bad else st,D=float(Dv),V=float(v[2*m]),it=it,err=float(np.nanmax(C[:h,2])),mu=float(np.nanmax(C[:h,3])),yT=float(v[i]) if st==TRAP else None,vT=float(v[j]) if st==TRAP else None,rT=float(rt),R=R,e=e or .1)
        if old and it>1 and old['cls']==o['cls']!=UNR and abs(old['D']-o['D'])<.03 and e<.4*np.exp(-o['D']/1.6): break
        old=o
        if st==REG: cn=v[2*m]
        else: cn=.5*(v[min(last+2,N-1)]+v[min(max(n-1,last+2),N-1)]) if st==UNR else v[min(i+2,N-1)]
        # local scale: distance to the focus over which the label resolution must improve
        e=.05*R/8 if e is None else max(e*.2,1e-13)
        c=float(min(max(cn,1e-6),R*.98));g=gridfor(R,N,c,e)
    if it==13 and o['cls']!=UNR: o['conv']=0
    if info: o.update(C=C,PH=PH,v=v,g=g,h=h)
    return o

def single(fun,g,ymin=0.):
    """class, D, focus label on one fixed grid; only center labels > ymin count for D"""
    C,PH,st,i,j,rt,last,n,_,_=go(fun,g);h=max(last,0)//2+1;q=C[:h,1]
    if h<3 or not np.isfinite(q[:h-1]).any(): return UNR,-9.,0.,PH,h,C
    if ymin>0: q=np.where(g[0][::2][:h]>ymin,q,1e-99)
    if not np.isfinite(q).any(): return UNR,-9.,0.,PH,h,C
    m=int(np.nanargmax(q));return st,float(.5*np.log(q[m]+1e-300)),float(g[0][2*m]),PH,h,C
AUX=[None]               # (label, core) of the second cluster; None: center, R/160
def gridfor(R,N,c,e):
    x=AUX[0] or (0.,R/160);z=AUX[0] is not None;return grid(R,N,min(max(c,1e-6),.98*R),max(e,1e-13),.6 if z else .75,min(x[0],.9*R),x[1],.3 if z else .12)
def zoom(fam,lo,hi,V,R=8.,N=801,stages=6,shr=.05,e0=.02,wmin=1e-15,ymin=0.):
    """follow the largest D on lo<p<hi. fam(p) -> data function. Each stage: fixed grid (core eps), 9-point zoom until the width is below eps-resolution; then refocus the grid on the center label of largest curvature, widen, repeat.
    returns best p, grid, D at the best p, list of (p,D,cls) on the final grid, history"""
    e=e0;H=[];best=None;w0=hi-lo
    for s in range(stages):
        g=gridfor(R,N,V,e);S=[];a,b=lo,hi
        for r in range(40):
            ps=np.linspace(a,b,9)
            for p in ps:
                if r and any(p==q[0] for q in S): continue
                x=single(lambda v:fam(v,p),g,ymin);S.append((float(p),x[1],x[0],x[2]))
            S.sort();k=max(range(len(S)),key=lambda k:S[k][1]);a,b=S[max(k-1,0)][0],S[min(k+1,len(S)-1)][0]
            if b-a<wmin*abs(b): break
        p,D,c,V=S[k];H.append((s,e,p,D,c,V))
        if best is None or D>best[2]: best=(p,g,D,S)
        w=max((hi-lo)*.02,1e-12*abs(p)) if s==0 else max(30*abs(H[-1][2]-H[-2][2]),1e-11*abs(p),1e-2*(hi-lo));lo,hi=p-w,p+w;e=max(e*shr,R*np.exp(-(D+np.log(R))/1.63))   # core not smaller than the distance of the last center label from the singular label
        if s>1 and D<H[-2][3]+.05 and D<H[-3][3]+.05: break
    return (*best,H)
def law(S,p):
    """slope of D against -log|p/p*-1| on each side between resolved ends"""
    out=[]
    for sg in (-1,1):
        x=np.array([(-np.log(abs(q[0]/p-1)),q[1]) for q in S if (q[0]-p)*sg>0 and abs(q[0]/p-1)>1e-13]);
        out.append(x)
    return out
