"""Counter-construction for 'naked => period mean of a1 > 0': center function kappa*U + A cos. Also a finer repeat of ensemble members with a large background error."""
from ensemble import *
def dd_(k): 
    P=P0*[.5,1.][k//48]; k%=48; ka=[.1,.2,.3,.4,.5,.55,.577,.62][k//6]; A=[0.02,.15,.3,.45,.6,.8][k%6]; n=240; U=np.arange(n)*P/n; return P,ka*U+A*[.6,1][P>2]*np.cos(2*np.pi*U/P),ka*P
def f(k):
    try: r=one(k,dd_,False,False); P,c,d=dd_(k); r['ka']=d/P; return r
    except Exception as e: return dict(seed=k,stat=repr(e)[:60])
def fine(s):
    P,c,_=seeds(s); r=np.random.default_rng(s); co=r.normal(size=(3,2))*np.array([1,.5,.25])[:,None]; amp=[.35,.7,1.0,1.3][(s//3)%4]; co=co*amp/np.sqrt((co**2).sum())*[.6,1,1.3][s%3]
    out=[]
    for n in (240,480,960):
        S=march(center(P,n,co),P,L=60.); a=cone(S)['a'].mean(); l=rate(S,a,True,40.); out.append((n,round(l[0],4),round(l[1],4),round(l[0]/2/a,3),round(l[2],4)))
    return s,P/P0,round(a,4),out
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(8) as p:
        for r in p.imap(f,range(96)):
            if r.get('stat')!='ok': print(r['seed'],r.get('stat')); continue
            print('P/P0 %.1f drift %.3f seed %d | A0 %.3f m %.3f |th| %.2f %s %s | mean a1: Q %+.3f '%(r['P']/P0,r['ka'],r['seed'],r['A0'],r['m'],r['thmax'],r['naked1'],r['naked2'],r['Q'])+' '.join('w%g_%g %+.3f'%(*k,r['m%g_%g'%k]) for k in PQ),flush=True)
        for r in p.imap(fine,[0,7,9,12,23,33,34,22]): print('fine',r,flush=True)
