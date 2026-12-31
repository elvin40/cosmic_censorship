"""3(c): last VERIFIED REGULAR and first VERIFIED TRAPPED amplitude (two resolutions each, N and 2N-1). Lines of sharp/gap.py (48). grids: 'u' uniform, 'c' clustered at the critical ray (core for 1-s/s*=1e-10). gap.jsonl, skip-if-done.
All tested amplitudes are stored with their class, so the band [r,b] and any class out of order can be read from the file."""
from lines import *;import json,importlib.util
from multiprocessing import get_context
def glines(k):
    import convex
    if k<11: return list(EL.L().items())[k]
    if k<16: p=(.3,.8,1.05,1.2,1.5)[k-11];return 'power%.2f'%p,(2.,lambda r:np.abs(1-r*r)**p*np.exp(-(r/1.4)**6))
    if k<18: s=(1,-1)[k-16];return 'log%d'%s,(3.,lambda r:np.cos(6*np.log(np.hypot(r-1,1e-4))*s)*np.exp(-(r/1.8)**6)*(1 if s>0 else r))
    return 'rnd%d'%(k-18),(4.,lambda r:convex.rnd(np.random.default_rng(k-18),r))
def job(z):
    k,g,N=z;n,(R,f0)=glines(k);f=lambda v:f0(v+1e-300)
    try:
        if g=='u': gr=lambda m:lin(R,m)
        else: gr=cray(R,f,801,.23,1e-10)[1](1e-10)
        v,vp=gr(2*N-1);t=thr(v,vp,f(v),1e-13);S={}
        def cls(s):
            if s not in S: S[s]=classify(f,s,gr,N)[0]
            return S[s]
        # start: go out from the threshold of the finer grid until the class is verified (factor 10 per step), then bisect log|s/t-1|
        o=[]
        for sg,want in ((-1,REG),(1,TRAP)):
            e=1e-13;good=None
            while e<.3:
                if cls(t*(1+sg*e))==want: good=e;break
                e*=10
            if good is None: o.append(np.nan);continue
            if good>1e-13:
                a,b=np.log(good/10),np.log(good)
                for _ in range(5):
                    m=(a+b)/2
                    if cls(t*(1+sg*np.exp(m)))==want: b=m
                    else: a=m
                good=np.exp(b)
            o.append(float(good))
            for q in np.geomspace(good,.3,12)[1:]: cls(t*(1+sg*q))
        return dict(z=list(z),line=n,thr=t,r=o[0],b=o[1],gap=o[0]+o[1],S=sorted((s/t-1,int(c)) for s,c in S.items()))
    except Exception as x: return dict(z=list(z),line=n,error=repr(x)[:200])
if __name__=='__main__':
    P=H+'/gap.jsonl';done={tuple(json.loads(l)['z']) for l in open(P)} if os.path.exists(P) else set()
    J=[(k,g,N) for N in (251,501,1001,2001) for g in 'uc' for k in range(48) if N<2001 or g=='u' and k in (0,1,3,4,8,16+2+9,18+11,18+14,18+0,18+5)];J=[j for j in J if j not in done]
    if len(sys.argv)>2: J=[j for j in J if int((sys.argv+['0'])[3])<=j[2]<=int(sys.argv[2])]
    with get_context('fork').Pool(int(sys.argv[1])) as p,open(P,'a') as fh:
        for r in p.imap_unordered(job,J): fh.write(json.dumps(r)+'\n');fh.flush()
