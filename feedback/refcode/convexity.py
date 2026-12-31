"""3(e): midpoint gap (K1+K2-2Km)/(K1+K2) of K at arrival, all rays with K1+K2>1e-6 beyond N/50 cells. Each datum is x times its own threshold.
kinds: far = two independent random data (pairing/convex.rnd); near = h2 is h1 plus 10 % of another datum, rescaled to its own threshold (chord almost tangent to the boundary); echo = echoing profiles 2 and 3 of different phase. convexity.jsonl"""
from lines import *;import json,convex
from multiprocessing import get_context
def pair(kind,sd):
    g=np.random.default_rng(10000+sd)
    if kind=='echo': a,b=g.choice(16,2,replace=False);F=lambda i:ec(z2 if i<8 else z3,int(i%8));return 2.,F(a),F(b),0
    # seeds so that the same function is built on every grid
    s1,s2=g.integers(10**6,size=2);F=lambda s:(lambda v:convex.rnd(np.random.default_rng(s),v+1e-300));return 4.,F(s1),F(s2),kind=='near'
def job(z):
    kind,sd,x,N=z
    try:
        R,f1,f2,near=pair(kind,sd);v,vp=lin(R,N);n=lambda h:h*thr(v,vp,h,1e-13);h1=n(f1(v));h2=n(f2(v))
        if near: h2=n(h1+.1*h2)
        K=[];r=[]
        for h in (h1,h2,(h1+h2)/2):
            A,E,C,T,last,m=go(v,vp,x*h,jump=1e9);res=np.max(C[:,8])
            if last<N-1 or not res<TOL: return dict(z=list(z),fail=len(K),res=float(res))
            K.append(Klog(E,vp[::2])[0]);r.append(float(res))
        a=K[0]+K[1];g=(a>1e-6)&(np.arange(len(a))>=N//100);q=np.where(g,(a-2*K[2])/np.where(g,a,1),np.inf);i=int(q.argmin());qK=[float(np.where(K[2]>=fl,q,np.inf).min()) for fl in (.02,.3)];return dict(z=list(z),gapK=qK,gap=float(q[i]),v=float(v[2*i]),Kmid=float(K[2][i]),Kmax=[float(k.max()) for k in K],res=max(r),dist=float(np.abs(h1-h2).max()/np.abs(h1).max()))
    except Exception as e: return dict(z=list(z),error=repr(e)[:200])
def interior():
    phi=lambda r:.5*np.log((r*r+1e-16)/(r*r+2.5e-5));hl=lambda r:phi(r)+r*r*(1/(r*r+1e-16)-1/(r*r+2.5e-5));bump=lambda v:np.exp(-((v-1)/.05)**2);V=1.3;D=[(.3816,.56),(.3384,.84),(.36,.70)];a=1e-9
    L=np.log1p(V/a);S=lambda v:np.log1p(v/a)/L+.6/np.arcsinh(1/.08)*(np.arcsinh((v-1)/.08)+np.arcsinh(1/.08))
    for N in (601,1201,2401):
        T=S(V);x=np.linspace(0,T,N);lo=np.full(N,np.log(1e-14));hi=np.full(N,np.log(V))
        for _ in range(200): m=(lo+hi)/2;k=S(np.exp(m))<x;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
        v=np.exp(hi);v[0]=0;v[-1]=V;vp=T/(N-1)/(1/(v+a)/L+.6/np.arcsinh(1/.08)/np.sqrt((v-1)**2+.0064));Q=[]
        for x_,z_ in D: A,E,C,Tr,last,m=go(v,vp,x_*hl(v)+z_*bump(v),store=1,jump=1e9);Q.append((-np.log1p(A[:,0,0,-1]/vp[-1]),last,np.max(C[:,8]),Klog(E,vp[::2])[0].max(),A[:,0,0]))
        i=np.arange(0,N,2);sd=lambda k:(k[0]+k[1]-2*k[2])/k[2];print('interior example N',N,'last',[q[1] for q in Q],'max|c|',['%.1e'%q[2] for q in Q],'max K at arrival %.4f %.4f %.4f'%tuple(q[3] for q in Q))
        print('   ',' '.join('y=%.0e: %.5f'%(y,sd([CS(np.log(v[i][1:]),q[0][1:])(np.log(y)) for q in Q])) for y in (1e-8,1e-7,1e-6,1e-3)),'arrival: %.4f'%sd([q[0][-1] for q in Q]),flush=True)
if __name__=='__main__':
    if len(sys.argv)<3: interior()
    P=H+'/'+(sys.argv[2] if len(sys.argv)>2 else 'convexity')+'.jsonl';done={tuple(json.loads(l)['z']) for l in open(P)} if os.path.exists(P) else set()
    J=[(k,s,x,N) for N in (401,801,1601) for x in (.9,.99,.999,.9999) for k,n in (('far',40),('near',40),('echo',16)) for s in range(n)];J=[j for j in J if j not in done and (len(sys.argv)<3 or j[2]>.99 and (j[3]<1601 or j[0]=='echo'))]
    with get_context('fork').Pool(int(sys.argv[1])) as p,open(P,'a') as fh:
        for r in p.imap_unordered(job,J): fh.write(json.dumps(r)+'\n');fh.flush()
