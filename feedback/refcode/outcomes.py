"""3(d): number of changes of the verified class along s h0. 400 random lines of scan/adv.py + L1..L14 of scan/lines.py = 414; two-pulse lines of ANALYTIC 7.1. 121 amplitudes per line, the values of adv.py: 61 logarithmic (0.1 to 3 times the threshold) and 60 at 1e-4 to 0.3 from it. Unresolved runs are listed and do not count. outcomes.jsonl, skip-if-done."""
from lines import *;import json,importlib.util
from multiprocessing import get_context
def load(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);w=os.getcwd();os.chdir(os.path.dirname(p));a=sys.argv;sys.argv=['x'];s.loader.exec_module(m);sys.argv=a;os.chdir(w);return m
CSs=np.arange(1,4.6,.5)
def two(q):
    def f(v): v=v+1e-300;return TI*EL.G(v,1,.3)+q*TO*EL.G(v,5,.4)
    return f
def job(z):
    n,N=z
    try:
        if n[:3]=='adv':
            w8=np.random.default_rng(int(n[3:])).normal(size=8);w8/=np.linalg.norm(w8);R=6.3;f=lambda v:sum(x*A*EL.G(v+1e-300,c,.35) for x,A,c in zip(w8,AI,CSs))
        elif n[:3]=='two': R=6.5;f=two(float(n[3:]))
        else: R,g=SL.L[n];f=lambda v:g(np.maximum(v,1e-12))
        gr=lambda m:lin(R,m)
        v,vp=gr(2*N-1);t=thr(v,vp,f(v),1e-12);d=10**np.linspace(-4,-.5,30);s=np.sort(np.r_[t/10*30**(np.arange(61)/60),t*(1-d),t*(1+d)]);c=[];y=[]
        for x in s:
            k,a,b=classify(f,x,gr,N);c.append(k);y.append(float(b[3][0]) if k==TRAP else None)
        w=[k for k in c if k!=UNR];ch=sum(p!=q for p,q in zip(w,w[1:]))
        return dict(z=list(z),thr=t,changes=ch,n=[c.count(k) for k in range(3)],unres=[float(x/t-1) for x,k in zip(s,c) if k==UNR],cls=''.join(map(str,c)),ycone=y if n[:3]!='adv' else None,s=[float(x) for x in s/t] if n[:3]!='adv' else None)
    except Exception as x: return dict(z=list(z),error=repr(x)[:200])
if __name__=='__main__':
    SL=load('scanlines',H+'/../scan/lines.py');AD=load('scanadv',H+'/../scan/adv.py');AI=AD.AI;v,vp=lin(2.9,801);TI=thr(v,vp,EL.G(v+1e-300,1,.3),1e-13);v,vp=lin(6.5,1601);TO=thr(v,vp,EL.G(v+1e-300,5,.4),1e-13)
    P=H+'/outcomes.jsonl';done={tuple(json.loads(l)['z']) for l in open(P) if l.rstrip().endswith('}')} if os.path.exists(P) else set()
    J=[('two%g'%q,801) for q in (1.03,1.08,1.2)]+[(l,1001 if SL.L[l][0]>7 else 501) for l in SL.L]+[('adv%d'%k,401) for k in range(int(sys.argv[2]))];J=[j for j in J if j not in done]
    with get_context('fork').Pool(int(sys.argv[1])) as p,open(P,'a') as fh:
        for r in p.imap_unordered(job,J): fh.write(json.dumps(r)+'\n');fh.flush()
