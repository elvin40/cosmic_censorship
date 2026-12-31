"""Threshold coordinate on a one-parameter family. usage: scan.py family N ; appends one JSON line per point to scan_<family>_<N>.jsonl, skips finished points.
Reference scheme refcode/ref.py. delta=(p-p*)/p*, p* tuned on EACH grid.
dispersal: Rmax = max over the center of 2 (phi_tau)^2 (absolute Ricci scalar). collapse: areal radius r_AH(v)=2m where ray v meets 1-2m/r=0; MV = r_AH(V)/2, V = first singular ray at threshold; Mlast = r_AH/2 at the last ray reached."""
import sys,os,json
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','refcode'))
import numpy as np,ref
gd=lambda v:v**2*np.exp(-(v/.6)**2)*(3-2*(v/.6)**2)
def many(v):
    s=0*v
    for k in range(9): c=2.*2.**-k;s=s+(-1)**(k//2)*np.exp(-((v-c)/(.18*c))**2)
    return s
F=dict(gauss=lambda v,p:p*(v/.5)**2*np.exp(-((v-.8)/.25)**2),
       compact=lambda v,p:p*gd(v),
       many=lambda v,p:p*many(v),
       mixed=lambda v,p:3.5*gd(v)+p*np.sin(4*v)*np.exp(-v**2))
BR=dict(gauss=(.4,.6),compact=(4.,5.),many=(.0,2.),mixed=(0.,1.))
R=8.
def grid(N,cl):
    cl=list(cl)+[(1.,1.,.15)];W=sum(c[2] for c in cl)+.15          # (center, core, weight) + uniform part
    n=[(np.arcsinh((R-c)/e)+np.arcsinh(c/e)) for c,e,w in cl]
    s=lambda v:(.15*v/R+sum(w*(np.arcsinh((v-c)/e)+np.arcsinh(c/e))/q for (c,e,w),q in zip(cl,n)))/W
    x=np.linspace(0,1,N);lo=np.zeros(N);hi=np.full(N,R)
    for _ in range(70): m=(lo+hi)/2;q=s(m)<x;lo=np.where(q,m,lo);hi=np.where(q,hi,m)
    v=hi;v[0]=0;v[-1]=R
    return v,W/(.15/R+sum(w/q/np.sqrt((v-c)**2+e**2) for (c,e,w),q in zip(cl,n)))/(N-1)
def tune(f,g,a,b):
    """last parameter with a regular run on this grid"""
    def ok(p):                                              # same test as ref.one, class REG
        A,E,C,T,last,n=ref.go(*g,f(g[0],p),jump=1e9)
        return last>=len(g[0])-1 and np.max(C[:,8])<ref.TOL
    w=b-a
    while not ok(a): a-=w
    while ok(b): b+=w
    while 1:
        m=(a+b)/2
        if m in(a,b): return a
        if ok(m): a=m
        else: b=m
def center(f,g,p):
    A,E,C,T,last,n=ref.go(*g,f(g[0],p),jump=1e9);q=np.log(2*(C[:,9]/C[:,0])**2+1e-300);j=int(np.nanargmax(q[2:-2]))+2
    a,b,c=q[j-1],q[j],q[j+1];t=(a-c)/(2*(a-2*b+c)) if a-2*b+c<0 else 0.   # parabola in the grid index
    return np.exp(b-(a-c)*t/4),g[0][2*j],np.nanmax(C[:,4]),np.nanmax(C[:,8])
def horizon(f,g,p):
    v=g[0];A,E,C,T,last,n=ref.go(*g,f(v,p),store=2);H=last//2+1;act=C[:H,7].astype(int);r=A[:H,1,0];x=1-2*A[:H,3,0]/np.where(r>0,r,1)
    N=len(v);i2=2*np.arange(H)[:,None];ok=(np.arange(N)[None]<act[:,None])&(np.arange(N)[None]>i2+8);neg=ok&(x<=0);out=[]
    for j in np.nonzero(neg.any(0))[0]:
        i=int(np.argmax(neg[:,j]))
        if i and x[i-1,j]>0: w=x[i-1,j]/(x[i-1,j]-x[i,j]);out.append((v[j],r[i-1,j]+w*(r[i,j]-r[i-1,j]),v[2*i-2]+w*(v[2*i]-v[2*i-2])))
    return np.array(out),C
if __name__=='__main__':
    fam=sys.argv[1];N=int(sys.argv[2]);f=F[fam];ex=[(0.,.02,.3)] if fam=='many' else []
    fn=os.path.join(D,f'scan_{fam}_{N}.jsonl');done=set()
    if os.path.exists(fn): done={(q['side'],q['i']) for q in map(json.loads,open(fn))}
    a,b=BR[fam];V=2.;e=.1
    for it in range(6):
        g=grid(1601,ex+[(V,e,1.)]);p=tune(f,g,a,b);V=center(f,g,p)[1];e=max(e/4,3e-4);w=1e-3*abs(p) if it else .02;a,b=p-w,p+w
    p0=p;print(fam,'p*',p,'V',V,flush=True)
    out=open(fn,'a')
    def put(q): out.write(json.dumps(q)+'\n');out.flush()
    g=grid(N,ex+[(V,3e-4,1.)]);ps=tune(f,g,p0-1e-4,p0+1e-4)
    for i in range(0,61,1 if N<2000 else (6 if fam in ("many","mixed") else 3)):                                     # 6 points per decade, 1e-1 .. 1e-11
        d=10**(-1-i/6)
        if ('-',i) not in done:
            c=center(f,g,ps-d*abs(ps));put(dict(side='-',i=i,d=d,ps=ps,V=V,Rmax=c[0],y=c[1],mu=c[2],err=c[3]))
        if ('+',i) not in done:
            g1,p1,Y,eY=g,ps,None,1e-3
            for it in range(4):                             # zoom on the event horizon label Y
                h,_=horizon(f,g1,p1+d*abs(p1))
                if not len(h): break
                Y=h[-1,2];
                if it==3: break
                eY=[1e-5,1e-8,1e-12][it];g1=grid(N,ex+[(V,3e-4,.6),(Y,eY,.8)]);p1=tune(f,g1,ps-1e-7*abs(ps),ps+1e-7*abs(ps))
            if len(h):
                MV=float(np.interp(V,h[:,0],h[:,1])/2) if h[-1,0]>=V else None
                put(dict(side='+',i=i,d=d,ps=p1,V=V,MV=MV,Mlast=h[-1,1]/2,vlast=h[-1,0],Y=Y,curve=[[float(u) for u in q] for q in h[::max(1,len(h)//25)]]))
            else: put(dict(side='+',i=i,d=d,ps=p1,V=V,MV=None,Mlast=None))
