"""min over cyclic windows of [log growth of the leading vector - log growth of the next one]/T; size of e^xi|w| at xi=6 against xi=3 (smooth at C: ratio ~1; rough: e^{3(1-e1)}, e1=<a>/(1-<a>) if <1); two grids."""
from fields import *; from multiprocessing import Pool
J=[(n,('word',n),f) for n in ('a','b','ab','aabb','abaab') for f in (0,1)]+[('2f 1.5 8/5',('twofreq',1.5,.5,8,5),0),('2f .8 8/5',('twofreq',.8,.5,8,5),0),('slow 2.2 f=4',('slow',2.2,4),0),('window 2 n=8',('window',2,2.,8),0)]
def job(q):
    n,a,f=q; w=n[0] in 'ab'; c,P,dr=globals()[a[0]](*a[1:],nn=300 if f else 200); d=(.0125,.01)[f] if w else .04; b=B2(c,P,X=8. if w else 14.,d=d,L=max(50.,2.1*P),dT=.02 if w else .05)
    r,rec,z=lyap(b,burn=8. if w else 40.,maxper=12,bf=.5 if w else .8); g=rec.copy(); g[:,1]-=g[:,2]; i3,i6=round(3/d),round(6/d); s=np.exp(b.G.xi)*np.abs(b.W); return n,'d',d,'r',np.round(r[:3],4).tolist(),'a',round(z['a'],4),'gap windows 1.72 3.45 6.9',[round(winmin(g,P,T),2) for T in (1.72,3.45,6.9)],'e^xi|w| at 3, 6: %.3g %.3g'%(s[:,i3].max(),s[:,i6].max()),'min,max a on C %.3f %.3f'%((lambda v:(min(v),max(v)))([b.co(t)['a'] for t in b.T_]))
if __name__=='__main__':
    with Pool(5) as p:
        for r in p.imap_unordered(job,J): print(*r,flush=True)
