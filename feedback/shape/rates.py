"""Rates of the half-period map compressed orthogonally in weighted H^k norms (route_near/orth.py), k large enough that the essential level at C, rate <a>-(k-1/2)(1-<a>), is low.
Mode accepted: a partner within TOL (in log z / H) in every setting (map, k, m). args: runs(sol:M:steps,..) kinds [klist] [TOL]. appends to rates.jsonl"""
import sys,os,json; sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__)); RN=os.path.join(HERE,'..','route_near'); sys.path.insert(0,RN)
os.environ.setdefault('NORM','.001,.2')
from orth import *
HERE=os.path.dirname(os.path.abspath(__file__))        # the star import overwrites HERE with route_near
runs=[tuple(map(int,q.split(':'))) for q in sys.argv[1].split(',')]; ks=eval('['+(sys.argv[3] if len(sys.argv)>3 else '2,3')+']'); TOL=float(sys.argv[4]) if len(sys.argv)>4 else .004; ops={}
def mp(n,M,st,kind,l):
    for d in (HERE,RN):
        f=d+'/data/map_%d_%s%d_M%d_s%d.npz'%(n,kind,l,M,st)
        if os.path.exists(f) and int(np.load(f)['i'])>=st: return f
    return HERE+'/data/map_%d_%s%d_M%d_s%d.npz'%(n,kind,l,M,st)
def get(o,n,M,st,kind,l):
    f=mp(n,M,st,kind,l)
    if RN not in f or HERE in f: return halfmap(o,kind,l,st,f)
    Y=np.load(f)['Y'].copy()
    if kind=='polar': Y[:o.M]*=-1
    return Y
if __name__=='__main__':
  for kd in sys.argv[2].split(','):
    kind,l=kd.split(':'); l=int(l); S=[]; lab=[]
    for n,M,st in runs:
        o=ops.setdefault((n,M),Op(n,M)); Y=get(o,n,M,st,kind,l); ms=[int(.4*M),int(.5*M),int(.6*M)]
        for k in ks:
            Cm,b=compress(o,Y,l,k,max(ms))
            for m in ms: j=np.concatenate([np.arange(m)+i*max(ms) for i in range(b)]); w=np.linalg.eigvals(Cm[np.ix_(j,j)]); w=w[(w.imag>-1e-12)&(abs(w)>1e-4)]; S.append(w[np.argsort(-abs(w))]); lab.append((M,k,m))
    H=o.H; d=lambda z,s:np.min(np.hypot(np.log(abs(s)/abs(z)),np.angle(s/z)))/H; acc=[]
    for z in S[-1][:60]:
        q=[d(z,s) for s in S]
        if max(q)<TOL: acc.append((float(np.log(abs(z))/H),float(abs(np.angle(z))/np.pi),float(max(q))))
    un=[]                                                   # largest unmatched rate per setting
    for s in S: r=[np.log(abs(z))/H for z in s if not any(abs(np.log(abs(z))/H-a)+abs(abs(np.angle(z))/np.pi-p)<3*TOL for a,p,_ in acc)]; un.append(round(float(max(r)),3))
    print('sol',runs[0][0]%100,kind,l,'accepted',' '.join('%+.4f(%.3f;%.0e)'%a for a in acc[:8]),'| unmatched level min %.2f'%min(un),dict(zip(['%d/%d/%d'%q for q in lab],un)) if '-v' in sys.argv else '',flush=True)
    open(HERE+'/rates.jsonl','a').write(json.dumps(dict(runs=runs,kind=kind,l=l,ks=ks,tol=TOL,acc=acc,unmatched=un,settings=lab))+'\n')
