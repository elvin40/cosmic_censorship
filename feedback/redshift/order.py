"""Pointwise ordering in s of g, gb, r, K, mu, m at fixed (u,v), fixed label pair (v',v) (cone that starts when ray v' arrives), fixed (u,r).
Lines L1-L14 of ../scan and random lines of ../scan/adv.py. order.csv: line,N,s1,s2,frame,quantity,size,viol,where: size=max change in the expected direction, viol=max change in the wrong direction."""
import csv,json
from multiprocessing import get_context
from red import *
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../scan'))
import lines,adv
os.chdir('../redshift')
C=json.load(open('../scan/changes.json'))
D={l:(R,f,C[l]['changes'][0][1]) for l,(R,f) in lines.L.items()}
def rnd(sd):
    a=np.random.default_rng(sd).normal(size=8);a/=np.linalg.norm(a);a=a*adv.AI
    return (6.3,lambda r:sum(x*G(r,c,.35) for x,c in zip(a,adv.CS)),adv.S(a/adv.AI))
for sd in range(10): D['R%d'%sd]=rnd(sd)
X=[.1,.3,.5,.7,.85,.95,.99,.9999,1.02,1.1,1.3,1.7]
def one(z):
    l,N=z;R,f,s0=D[l];r=grid(R,N);h=f(r);jj=np.unique(np.linspace(N//50,N-12,60).astype(np.int64));us=np.linspace(0,2*R,62)[1:-1];out=[];p=None
    vv=np.arange(N//50,N,N//150)
    for x in X:
        a=run(r,s0*x*h,us,jj);A,B=a[7],a[8]
        Q={}
        for nm,S in (('u,v',A),('labels',B)):
            t=S[:,:,vv];rr,g,gb,K=t[:,0],t[:,1],t[:,2],t[:,3];Q[nm]=dict(g=g,gb=gb,r=-rr,K=K,mu=1-gb/g,m=rr*(1-gb/g)/2)
        rg=np.linspace(R/50,R,150);W=dict(g=[],gb=[],mu=[],m=[])
        for k in range(len(us)):
            ok=np.isfinite(A[k,0]);t=A[k][:,ok]
            if ok.sum()<20: g=gb=np.full(150,np.nan)
            else: g,gb=[np.interp(rg,t[0],t[i],left=np.nan,right=np.nan) for i in (1,2)]
            W['g'].append(g);W['gb'].append(gb);W['mu'].append(1-gb/g);W['m'].append(rg*(1-gb/g)/2)
        Q['u,r']={k:np.array(w) for k,w in W.items()};Q['rays']=dict(U=-a[5][vv][None],Kc=a[6][vv][None])
        if p:
            for fr in Q:
                for q in Q[fr]:
                    d=Q[fr][q]-p[2][fr][q]
                    if not np.isfinite(d).any(): continue
                    i=np.unravel_index(np.nanargmin(d),d.shape);k,c=i
                    yax=us[k] if fr[0]=='u' else r[jj[k]] if fr=='labels' else 0;xax=rg[c] if fr=='u,r' else r[vv[c]]
                    out.append([l,N,p[0],x,fr,q,'%.4g'%np.nanmax(d),'%.4g'%max(0,-np.nanmin(d)),'%.3f|%.3f|%.5g'%(yax,xax,p[2][fr][q][i])])
            if a[0]==0: out.append([l,N,p[0],x,'max','G','%.6g'%a[2],'%.3g'%max(0,p[1][2]-a[2]),''])
        p=(x,a,Q)
    return out
if __name__=='__main__':
    F='order.csv';done={(q[0],int(q[1])) for q in csv.reader(open(F))} if os.path.exists(F) else set()
    J=[(l,N) for N in (1000,2000) for l in D if (l,N) not in done]
    with open(F,'a',newline='') as fh,get_context('fork').Pool(8) as p:
        for o in p.imap_unordered(one,J): csv.writer(fh).writerows(o);fh.flush()
    T={}
    for l,N,a,b,fr,q,sz,v,w in csv.reader(open(F)): T.setdefault((fr,q),{}).setdefault((l,a,b),{})[N]=(float(sz),float(v),w)
    for k,t in sorted(T.items()):
        ok=lambda e:'1000' in e and '2000' in e and min(x[1]/(x[0]+x[1]+1e-300) for x in e.values())>.01 and .5<e['1000'][1]/e['2000'][1]<2
        bad={c:e for c,e in t.items() if ok(e)};low={c for c in bad if float(c[2])<1}
        print(k,'pairs',len(t),'stable violations >1%:',len(bad),'lines',len({c[0] for c in bad}),'both s dispersing',len(low))
        for c,e in sorted(bad.items(),key=lambda z:-z[1]['2000'][1]/z[1]['2000'][0])[:2]: print('      ',c,e)
