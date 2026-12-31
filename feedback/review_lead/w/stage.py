"""second stage: slice of the tuned run at similarity time T0, radius in units of r_C, new three-parameter family h=B*(1+a)+b*f2+c*f3, x=r/r_C.  make: stage.py make in.jsonl c lo|hi T0 out.npz"""
from ev4 import *; from scipy.interpolate import CubicSpline; import json,os
from multiprocessing import get_context
f2=lambda x:np.exp(-(x/.5)**2); f3=lambda x:x*x*np.exp(-x*x)
def make(f,c,k,T0,out):
    import zoomC as Zc
    from jumpC import sched
    r=Zc.rgrid(1500); th=sched(r,-5.96e-5,1e-4); d=[d for d in map(json.loads,open(f)) if abs(d['c']-c)<1e-9][0]; F_=Zc.Fam(r,th); lo,hi=d['lo'],d['hi']; q=F_.tune(d[k]['b'],d['c'],d[k]['a'],1e-9); us=(lo['us']+hi['us'])/2; vs=(lo['v']+hi['v'])/2
    o=run(r,F_.h(q['a'],q['b'],q['c']),np.array([us-np.exp(-T0)]),.9,True,1.,th); S=o[4][0]; m=np.isfinite(S[0]); R,h=S[0][m],S[1][m]; rC=np.interp(vs,r[m],S[0][m]) if len(r)==len(m) and False else None
    n=len(R); kC=np.interp(vs,r,np.arange(len(r)))-(len(r)-n); rC=np.interp(kC,np.arange(n),R); u0=o[3][np.argmax(o[3][:,0]>=us-np.exp(-T0)),0]
    x=np.r_[0,R/rC]; y=np.r_[h[0]+(h[0]-h[1])*R[0]/(R[1]-R[0]),h]; np.savez(out,x=x,h=y,rC=rC,us=(us-u0)/rC,T0=T0); print('rC',rC,'x max',x[-1],'rays inside C',int(kC),'(u*-u)/rC',(us-u0)/rC,'phi_c',y[0])
class Fam2:
    def __init__(s,f,N,a=.35,b=1.7,R=3.,frac=.85,th=np.empty(0)):
        z=np.load(f); n=int(N*frac); n1=int((N-n)*.7); n2=N-n-n1; R=min(R,float(z['x'][-1])*.995); s.r=np.r_[np.arange(1,n1+1)*a/n1,a+(b-a)*np.arange(1,n+1)/n,b+(R-b)*np.arange(1,n2+1)/n2]; s.B=CubicSpline(z['x'],z['h'])(s.r); s.us=float(z['us']); s.M=np.array([s.B,f2(s.r),f3(s.r)]).T; s.th=th; s.T0=float(z['T0'])
    def h(s,a,b,c): return s.B+s.M@np.array([a,b,c])
    def _b(s,b,c,lo,hi,tol,th):
        f=lambda a:int(run(s.r,s.h(a,b,c),NS,.9,False,1.,th)[0]!=0); w=max(hi-lo,1e-9)
        while f(lo)==1: hi=lo; lo-=w; w*=2
        while f(hi)!=1: lo=hi; hi+=w; w*=2
        while hi-lo>tol:
            m=(lo+hi)/2
            if m<=lo or m>=hi: break
            if f(m)==1: hi=m
            else: lo=m
        return lo,hi
    def tune(s,b,c,a0=0.,w=1e-3,tol=1e-18):
        lo,hi=s._b(b,c,a0-w,a0+w,1e-8 if len(s.th) else tol,np.empty(0))
        if len(s.th): lo,hi=s._b(b,c,lo,hi,tol,s.th)
        o=run(s.r,s.h(hi,b,c),NS,.9,True,1.,s.th); return dict(a=hi,b=b,c=c,us=o[1],v=float(s.r[min(o[2],len(s.r)-1)]),o=o)
    def sched(s,b,c,cut=5.):
        q=s.tune(b,c,0.,1e-3,1e-13); H=q['o'][3]; T=-np.log(np.maximum(q['us']-H[:,0],1e-300)); s.th=H[:int(np.argmax(T>cut)),6]; return s.th
def summ(q,off): return ' '.join('(%.2f|%s|%s)'%(x[1]+off,x[2],x[3]) for x in show(dict(b=q['o'],us=q['us'])))
def Jm(a):
    f,N,b,c=a; F_=Fam2(f,N); q=F_.tune(b,c); return b,c,q['a'],q['us'],q['v'],summ(q,F_.T0+np.log(F_.us))
def Jj(x):
    f,N,c,b0,b1,n,th,aw=x; F_=Fam2(f,N,th=th); off=F_.T0+np.log(F_.us)
    def Q(b,a,w): q=F_.tune(b,c,a,w); return dict(b=b,c=c,a=q['a'],us=q['us'],v=q['v'],s=summ(q,off))
    X=[Q(b0,0.,aw)]; X.append(Q(b1,X[0]['a'],aw))
    for _ in range(n):
        g=[abs(X[k+1]['v']-X[k]['v'])*(X[k+1]['b']-X[k]['b']>1e-16) for k in range(len(X)-1)]; k=int(np.argmax(g)); p,q=X[k],X[k+1]; X.insert(k+1,Q((p['b']+q['b'])/2,(p['a']+q['a'])/2,max(1e-9,abs(p['a']-q['a'])/50)))
    k=int(np.argmax([abs(X[k+1]['v']-X[k]['v']) for k in range(len(X)-1)])); return dict(c=c,N=N,lo=X[k],hi=X[k+1],gap=X[k+1]['us']-X[k]['us'],db=X[k+1]['b']-X[k]['b'],all=[(x['b'],x['a'],x['us'],x['v'],x['s']) for x in X])
def jumps(f,N,cs,bf,bw,n,out,aw=1e-3,pb=None,cut=5.):
    th=np.empty(0) if pb is None else Fam2(f,N).sched(*pb,cut); done={round(d['c'],15) for d in map(json.loads,open(out)) if d['N']==N} if os.path.exists(out) else set(); R=[]
    with get_context('fork').Pool(8) as P,open(out,'a') as fh:
        for r in P.imap(Jj,[(f,N,float(c),float(bf(c))-bw,float(bf(c))+bw,n,th,aw) for c in cs if round(float(c),15) not in done]): fh.write(json.dumps(r)+'\n');fh.flush();R.append(r);print('c %.6e db %.1e b %.12e gap %.6f'%(r['c'],r['db'],r['lo']['b'],r['gap']),*('\n   u*%.7f v%.4f %s'%(q['us'],q['v'],q['s'][:260]) for q in (r['lo'],r['hi'])),flush=True)
    return R
if __name__=='__main__':
    a=sys.argv
    if a[1]=='make': make(a[2],float(a[3]),a[4],float(a[5]),a[6])
    elif a[1]=='jump': jumps(a[2],int(a[3]),np.linspace(float(a[4]),float(a[5]),int(a[6])),lambda c:0*c,float(a[7]),int(a[8]),a[9])
    else:
        f,N,w,n=a[2],int(a[3]),float(a[4]),int(a[5]); g=np.linspace(-w,w,n)
        with get_context('fork').Pool(8) as P:
            for x in P.imap(Jm,[(f,N,b,c) for c in g for b in g]): print('b %8.1e c %8.1e a %.9f u* %.5f v %.4f %s'%x,flush=True)
