"""Search for a turning point of the threshold curve in a plane span(B1,B2) of data. Line of angle al: h=s*(cos(al) B1+sin(al) B2), al in [0,pi) (h and -h have the same outcome).
s*(al)=threshold. If a line has a window (collapse at s1, dispersal at s2>s1) and the threshold curve is connected, s*(al) has a jump, and bisection started from the left and from the right neighbor finds different roots.
 1. 181 angles, root bisected to 1e-12, bracket grown from the root of the left neighbor; repeated from the root of the right neighbor; different roots are recorded ("two").
 2. Intervals with |d ln s*|>DL are halved until |d ln s*|<=DL or width<1e-11. A remaining step is a jump.
 3. Between neighbors whose critical ray differs by >0.08, bisection in al for the change of the critical ray to width ~1e-14: jump of ln s* there ("corner").
 4. map (N=320): 120 angles x values of s, spacing 0.7% from 0.3 s* to 3 s*: number of outcome changes on each line.
Output per curve and N: out/<name>_<N>.json (skipped if present). Usage: fold.py set N nproc"""
import os,sys,json,numpy as np,time
from multiprocessing import get_context
import dn,ev
G=ev.G;DL=2e-3
def pulse(c,w): return lambda r:G(r+1e-300,c,w)
def osc(c,w,k,p): 
    def f(r):                                    # h=(r phi)', phi=even part of cos(k(r-c)+p) exp(-((r-c)/w)^2), complex step free: explicit derivative
        a=lambda x:np.cos(k*(x-c)+p)*np.exp(-((x-c)/w)**2);b=lambda x:-k*np.sin(k*(x-c)+p)*np.exp(-((x-c)/w)**2)-2*(x-c)/w**2*a(x)
        return a(r)+a(-r)+r*(b(r)-b(-r))
    return f
def fam3(c):
    def f(r):
        e=np.exp(-r*r/2);F=[e,(r*r-1.5)*e*.8,(r**4/2-2.5*r*r+15/8)*e*.6];D=[-r*e,.8*e*(2*r-r*(r*r-1.5)),.6*e*(2*r**3-5*r-r*(r**4/2-2.5*r*r+15/8))]
        return sum(x*(a+r*b) for x,a,b in zip(c,F,D))
    return f
def pt(i,j,n=8.):
    x,y=np.array([i,j])/n*np.sqrt(2); r2=min(x*x+y*y,2.); z=1-r2/2; w=np.array([z,x*np.sqrt(1-r2/4),y*np.sqrt(1-r2/4)]); return w/np.linalg.norm(w)
def comb(L): return lambda r:sum(a*f(r) for a,f in L)
def sets(which):
    S={}
    if which=='two':
        for c in (1.6,2.,2.5,3.,3.5,4.,5.,6.5):
            for w in (.15,.3,.6,1.2): S['two_%g_%g'%(c,w)]=(c+3*w,pulse(1,.3),pulse(c,w))
        for ci,wi in ((.3,.08),(.45,.1),(.6,.15)):
            for co,wo in ((1,.3),(1.5,.5)): S['in_%g_%g_%g'%(ci,co,wo)]=(co+3.5*wo,pulse(ci,wi),pulse(co,wo))
    if which=='osc':
        for c,w in ((2.5,.5),(3.5,.7),(5.,1.)):
            for k in (4.,9.):
                for p in (0.,np.pi/2): S['osc_%g_%g_%d'%(c,k,p>0)]=(c+3*w,pulse(1,.3),osc(c,w,k,p))
    if which=='three':
        for sd in range(20):
            g=np.random.default_rng(sd);n=3+sd%3;c=np.cumsum(np.r_[g.uniform(.3,1.2),g.uniform(.5,1.8,n-1)]);w=np.array([min(g.uniform(.12,.6),c[0]/2.5) if i==0 else g.uniform(.12,.6) for i in range(n)])
            P=[pulse(a,b) for a,b in zip(c,w)];R=float((c+3*w).max());k=1+sd%(n-1)   # inner group against outer group, each member near its own threshold
            S['three_%d'%sd]=(R,('grp',P[:k],list(g.uniform(.7,1.,k)*g.choice([-1,1],k))),('grp',P[k:],list(g.uniform(.7,1.,n-k)*g.choice([-1,1],n-k))))
    if which=='second':
        for e,(i,j) in enumerate(((1.9448,1.8328),(1.104,.9656))):
            c=pt(i,j);a=np.cross(c,[0,0,1.]);a/=np.linalg.norm(a);b=np.cross(c,a)
            for m in range(0,12,2): t=np.pi*m/12;S['second_%d_%d'%(e,m)]=(8.,('raw',c),('raw',np.cos(t)*a+np.sin(t)*b))
    return S
class Plane:
    def __init__(s,R,f1,f2,N,v=None):
        s.v=np.linspace(0,R,N+1) if v is None else v;s.n=0;s.nine=0;s.R=R;s.al0=None
        def mk(f):
            if isinstance(f,tuple) and f[0]=='raw': return fam3(f[1])(s.v)
            if isinstance(f,tuple): return sum(a*s.nrm(p(s.v)) for a,p in zip(f[2],f[1]))
            return s.nrm(f(s.v))
        s.b1,s.b2=mk(f1),mk(f2)
    def run(s,h):
        s.n+=1;o=dn.run(s.v,h);s.nine+=(o[0]==9 and o[4]<.9);return o
    def col(s,h): return s.run(h)[0]!=0
    def first(s,h,a=.01,f=1.05):
        while not s.col(a*h): a*=f
        return s.bis(h,a/f,a,1e-3)
    def nrm(s,h): return h*s.first(h)
    def bis(s,h,lo,hi,tol=1e-12):
        while hi-lo>tol*hi:
            m=(lo+hi)/2
            if s.col(m*h): hi=m
            else: lo=m
        return hi
    def h(s,al): return np.cos(al)*s.b1+np.sin(al)*s.b2
    def thr(s,al,g,tol=1e-12):
        h=s.h(al);w=1e-4
        if s.col(g*h):
            hi=g
            while s.col(g*(1-w)*h): hi=g*(1-w);w=min(4*w,.5*(1+w))
            lo=g*(1-w)
        else:
            lo=g
            while not s.col(g*(1+w)*h): lo=g*(1+w);w*=4
            hi=g*(1+w)
        x=s.bis(h,lo,hi,tol);return x,s.v[s.run(x*h)[1]]
def curve(P,A,DL=DL):
    """A sorted angles. returns dict angle->(s,vc), list of two-root angles, jumps"""
    T={};two=[];jumps=[];sup=P.first(P.h(A[0]))
    for k,a in enumerate(A):
        T[a]=P.thr(a,T[A[k-1]][0] if k else sup)
    for k in range(len(A)-1):
        q=P.thr(A[k],T[A[k+1]][0],1e-8)[0]
        if abs(np.log(q/T[A[k]][0]))>1e-7: two.append((A[k],T[A[k]][0],q))
    st=[(A[k],A[k+1]) for k in range(len(A)-1)]
    while st:
        a,b=st.pop()
        if abs(np.log(T[b][0]/T[a][0]))<=DL: continue
        if b-a<1e-11: jumps.append((a,b,T[a],T[b]));continue
        m=(a+b)/2;T[m]=P.thr(m,T[a][0]);q=P.thr(m,T[b][0])
        if abs(np.log(q[0]/T[m][0]))>1e-8: two.append((m,T[m][0],q[0]))
        st+=[(a,m),(m,b)]
    return T,two,jumps
def corners(P,T,dv=.08):
    A=sorted(T);C=[]
    for a,b in zip(A,A[1:]):
        if abs(T[a][1]-T[b][1])<dv: continue
        x,y=a,b;X,Y=T[a],T[b]
        while y-x>3e-14 and abs(X[1]-Y[1])>.03:
            m=(x+y)/2
            if m<=x or m>=y: break
            M=P.thr(m,X[0],2e-15 if y-x<1e-6 else 1e-13)
            if abs(M[1]-X[1])<=abs(M[1]-Y[1]): x,X=m,M
            else: y,Y=m,M
        if abs(X[1]-Y[1])>.03:
            # slopes on both sides at distance d from the corner
            sl=[]
            for d in (1e-3,1e-5,1e-7): 
                l,r=P.thr(x-d,X[0],1e-14)[0],P.thr(y+d,Y[0],1e-14)[0];sl.append((d,float(np.log(X[0]/l)/d),float(np.log(r/Y[0])/d)))
            C.append(dict(al=x,width=y-x,v=(float(X[1]),float(Y[1])),s=X[0],jump=float(np.log(Y[0]/X[0])),slopes=sl))
    return C
def island(P,T):
    A=np.array(sorted(T));S=np.log([T[a][0] for a in A]);bad=[];nr=0
    for a in np.linspace(0,np.pi,120,endpoint=False)+.003:
        s=np.exp(np.interp(a,A,S));h=P.h(a);x=s*np.exp(np.arange(np.log(.3),np.log(3.),.007));o=[P.run(y*h) for y in x];c=[q[0]!=0 for q in o];nr+=len(x)
        n=sum(p!=q for p,q in zip(c,c[1:]))
        if n!=1: bad.append((float(a),n,[float(y) for y,p,q in zip(x,c,c[1:]) if p!=q]))
    return bad,nr
def job(z):
    nm,(R,f1,f2),N,mp=z;F=f'out/{nm}_{N}.json'
    if os.path.exists(F): return nm+' present'
    t=time.time();P=Plane(R,f1,f2,N);sec=nm.startswith('second')
    A=np.r_[np.linspace(0,np.pi,182 if N<=500 else 62)[:-1],np.pi];dl=DL if N<=500 else 5e-3   # fewer angles on the fine grid
    if sec: d=10.**-np.arange(1.8,7.1,.25);A=np.unique(np.r_[A,d,np.pi-d])
    T,two,jumps=curve(P,A,dl);C=corners(P,T);K=sorted(T);sv=np.array([T[a][0] for a in K]);K=np.array(K);sl=np.diff(np.log(sv))/np.diff(K);i=int(np.argmax(abs(sl)))
    o=dict(name=nm,N=N,R=R,points=len(K),runs=P.n,nine=P.nine,two=two,jumps=jumps,corners=C,maxslope=float(abs(sl[i])),at=float(K[i]),v_at=float(T[K[i]][1]),margin=float(1/np.hypot(1,sl[i])))
    if mp: Q=Plane(R,f1,f2,320);bad,nr=island(Q,T);o.update(map_bad=bad,map_runs=nr,map_nine=Q.nine)
    o['time']=time.time()-t;o['T']=[(float(a),float(T[a][0]),float(T[a][1])) for a in K]
    json.dump(o,open(F+'.tmp','w'));os.replace(F+'.tmp',F)
    return f"{nm} N={N} pts {len(K)} runs {P.n} nine {P.nine} two-roots {len(two)} jumps {len(jumps)} corners {[(round(c['al'],4),[round(x,2) for x in c['v']],'%.1e'%c['jump']) for c in C]} maxslope {o['maxslope']:.3f} at {o['at']:.4f} margin {o['margin']:.3f} map_bad {len(o.get('map_bad',[]))} t {o['time']:.0f}"
if __name__=='__main__':
    os.makedirs('out',exist_ok=True);N=int(sys.argv[2]);S=sets(sys.argv[1]);J=[(k,z,N,N<=500) for k,z in S.items() if not os.path.exists(f'out/{k}_{N}.json')]
    if N>500: J=[(k,z,N,False) for k,z in list(S.items())[1::4] if not os.path.exists(f'out/{k}_{N}.json')]   # every fourth curve on the fine grid
    if len(sys.argv)>4: J=J[:int(sys.argv[4])]
    # closures cannot be pickled: workers rebuild the set by name (foldw.py)
    J=[(sys.argv[1],k,n,m) for k,_,n,m in J]
    with get_context('fork').Pool(int(sys.argv[3])) as p:
        for r in p.imap_unordered(work:=__import__('foldw').work,J): print(r,flush=True)
