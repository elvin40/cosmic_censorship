"""Candidates with period near 5: refine harmonics, then collocation Newton at several grids."""
import warnings; warnings.filterwarnings('ignore')
import shoot as sh; from search import *
def f(a):
    c,s=a; r=[q for q in map(json.loads,open(f'data/search_{c}_reg.jsonl')) if q['seed']==s][0]; y=np.array(r['y']); nc=20; alt=c=='alt'; o=['P2 %.4f r2 %.1e a %.4f'%(r['P2'],r['r2'],r['a2']),'|c| '+str(np.round(np.hypot(y[0:20:2],y[1:20:2]),3))]; sh.REG=0.
    for K,n in ((14,240),(20,320)):
        S=Shoot(K if alt else 2*K,n,alt,L=16.); y=np.r_[y[:nc],np.zeros(S.nc-nc),y[nc:]]; nc=S.nc; q=S.solve(y,max_nfev=20); y=q.x; R=S.res(y,True); o.append('K %d P %.4f res %.1e a %.4f mu %.4f'%(K,np.exp(y[nc]),np.linalg.norm(S.res(y)),R[1],R[2]) if R else 'x')
    o.append('|c| '+str(np.round(np.hypot(y[0:nc:2],y[1:nc:2]),3)[:14]))
    for g in ((24,44),(40,64),(48,80)):
        if not alt: g=(2*g[0]+1,g[1])
        p=Prob(*g,alt=alt); w=from_center(p,S.center(y,480),np.exp(y[nc]),L=18.,dr=0. if alt else y[nc+1])
        if w is None: o.append('no guess'); continue
        F=p.F(w); v,rr,ok=p.newton(w,tol=1e-9,it=60); o.append(str(g)+' start |F| %.1e'%np.sqrt(np.mean(F**2))+(' converged '+str({k:round(float(x),4) for k,x in info(p,v).items()}) if ok else ' stalled at %.1e, P %.3f'%(rr,1/v[p.n])))
    return a,o
if __name__=='__main__':
    L=[tuple([q.split(':')[0],int(q.split(':')[1])]) for q in sys.argv[1:]]
    with Pool(6) as P:
        for a,o in P.imap(f,L): print(a,*o,sep='\n  ',flush=True)
