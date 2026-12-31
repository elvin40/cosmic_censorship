"""Scan of the lines L1-L14 of SCAN.md 1.5. Results: runs.csv (every run, resumed), changes.json. Usage: lines.py"""
import csv,json,os,sys
from multiprocessing import get_context
Pool=get_context('fork').Pool
from scipy.interpolate import BarycentricInterpolator
from ev import *
HERE=os.path.dirname(os.path.abspath(__file__));CSV=HERE+'/runs.csv';N0=1200;PS=.22777742755451438
P=dict(A1=(1,.3),A2=(5,1),A3=(2.2,.5),A4=(9,.8),A5=(0,1),A6=(15,1))
def alone(k):
    c,w=P[k];r=grid(c+6*w,2400);f=lambda A:run(r,A*G(r,c,w))[0];A=.02
    while f(A)!=1:A*=1.1
    return k,bis(f,A/1.1,A,1e-7)[1]
f=HERE+'/alone.json'
if not os.path.exists(f):
    with Pool(6) as p: json.dump(dict(p.map(alone,P)),open(f,'w'))
A=json.load(open(f))
def g(k,r): return A[k]*G(r,*P[k])
def multi(seed):
    a=np.random.default_rng(seed).normal(size=8)
    def f(r):
        x=r[:,None]*.9*np.arange(8);e=np.exp(-(r/3)**2);return e*(((1-2*r*r/9)[:,None]*np.cos(x)-x*np.sin(x))@a)
    return f
def tail(r):
    e=np.exp(-(r/8)**2);q=r*r/(1+r*r);c=np.cos(5*r);phi=c*e*q;d=-5*np.sin(5*r)*e*q-2*r/64*c*e*q+c*e*2*r/(1+r*r)**2;return .1*A['A1']*(phi+r*d)
Z=dict(np.load(HERE+'/../crit_run_200_0.35_3.0.npz'))
def slc(j):
    x=.5*(1-np.cos(np.pi*np.arange(200)/199))*Z['R'][j];return lambda r:BarycentricInterpolator(x,Z['H'][j])(r)
US=2.7920843;Tz=-np.log(US-np.minimum(Z['u'],US-1e-9));J=[int(np.argmin(abs(Tz-t))) for t in (3.0,3.0+3.4453/4)]
L={'L1':(3.,lambda r:gauss(r,PS,.35)),'L2':(11.,lambda r:.5*g('A1',r)+g('A2',r)),'L3':(11.,lambda r:g('A1',r)+.5*g('A2',r)),'L4':(11.,lambda r:.9*g('A1',r)-g('A2',r)),
 'L5':(5.2,lambda r:g('A1',r)-g('A3',r)),'L6':(14.,lambda r:.9*g('A1',r)-.95*g('A2',r)+g('A4',r)),'L7':(20.,lambda r:g('A1',r)+tail(r)),'L8':(21.,lambda r:.9*g('A5',r)+g('A6',r)),
 'L9':(float(Z['R'][J[0]]),slc(J[0])),'L10':(float(Z['R'][J[1]]),slc(J[1])),'L11':(12.,multi(1)),'L12':(12.,multi(2)),'L13':(12.,multi(3)),'L14':(11.,lambda r:g('A1',r)+g('A2',r))}
HDR=['line','grid','N','s','outcome','u_stop','max_mu','r_at_mu','m_at_mu','u_mu09','rays_left']
def one(a):
    l,cs,N,s=a;R,f=L[l];r=grid(R,N,cs);return [l,'uniform' if not cs else '%.6f'%cs[0],N,repr(float(s))]+list(run(r,s*f(r)))
def load():
    if not os.path.exists(CSV): return {}
    return {(q[0],q[1],int(q[2]),q[3]):q for q in list(csv.reader(open(CSV)))[1:] if len(q)==len(HDR)}
def many(p,jobs,done):
    out={};todo=[]
    for a in jobs:
        k=(a[0],'uniform' if not a[1] else '%.6f'%a[1][0],a[2],repr(float(a[3])))
        if k in done: out[a[3]]=done[k]
        else: todo.append(a)
    new=not os.path.exists(CSV)
    with open(CSV,'a',newline='') as fh:
        w=csv.writer(fh)
        if new:w.writerow(HDR)
        for q in p.imap_unordered(one,todo): w.writerow(q);fh.flush();q=[str(x) for x in q];done[(q[0],q[1],int(q[2]),q[3])]=q;out[float(q[3])]=q
    return [int(out[a[3]][4]) for a in jobs]
def refine(p,l,lo,hi,N,cs,tol,done):
    """bracket of one change of outcome; 8 interior points per round, so extra changes inside the bracket are seen"""
    extra=False;a0,b0=lo,hi;w=0
    e=many(p,[(l,cs,N,lo),(l,cs,N,hi)],done)
    while e[0]==e[1] and w<4: w+=1;lo,hi=lo*(1-.01*2**w),hi*(1+.01*2**w);e=many(p,[(l,cs,N,lo),(l,cs,N,hi)],done)
    while hi-lo>tol*hi:
        s=[float(x) for x in np.linspace(lo,hi,10)];o=[e[0]]+many(p,[(l,cs,N,x) for x in s[1:-1]],done)+[e[1]];ch=[i for i in range(9) if o[i]!=o[i+1]]
        if not ch: return lo,hi,e,'lost'
        extra|=len(ch)>1;i=ch[0];lo,hi,e=s[i],s[i+1],[o[i],o[i+1]]
    return lo,hi,e,'extra changes' if extra else ''
if __name__=='__main__':
    print('alone',A,'slices',J,Tz[J],flush=True);done=load();res={}
    with Pool(8) as p:
        for l in (sys.argv[1:] or L):
            R,f=L[l];s=[float(x) for x in .1*10**(np.arange(-20,81)*np.log10(30)/60)]
            c=many(p,[(l,(),N0,x) for x in s],done);sc=s[c.index(1)] if 1 in c else None
            S=[float(x) for x in sc/10*30**(np.arange(61)/60)]
            o1=many(p,[(l,(),N0,x) for x in S],done);o2=many(p,[(l,(),2*N0,x) for x in S],done);ch=[i for i in range(60) if o1[i]!=o1[i+1]];ch2=[i for i in range(60) if o2[i]!=o2[i+1]]
            out=[]
            for i in ch:
                tol=1e-6 if l=='L1' else 1e-4;a,b,e,x=refine(p,l,S[i],S[i+1],N0,(),1e-4,done);q=done[(l,'uniform',N0,repr(b if e[1]==1 else a))];r=grid(R,N0);cs=(round(float(r[N0-int(q[-1])]),6),)
                for N in (N0,2*N0): a1,b1,e1,x1=refine(p,l,a*.995,b*1.005,N,cs,tol,done);out.append((N,a1,b1,e1,x1))
            res[l]=dict(first=c,scan_s=S,N=o1,N2=o2,changes=out);print(l,'rough',''.join(map(str,c)),'\n   N ',''.join(map(str,o1)),'\n   2N',''.join(map(str,o2)),'changes',len(ch),len(ch2));[print('    ',y) for y in out];sys.stdout.flush();json.dump(res,open(HERE+'/changes.json','w'))
