"""restart family (sliceB): jump of the label v of the critical ray in b at fixed c. args c0 c1 nc b0 b1 N nsplit file [halfwidth]: if c0==c1, one value"""
from zoomC import *
def JG(x):
    c,b0,b1,N,n,th=x; F_=Fam(rgrid(N),th)
    def Q(b,a,w): q=F_.tune(b,c,a,w); return dict(b=b,c=c,a=q['a'],us=q['us'],v=q['v'],s=summ(q))
    X=[Q(b0,0.,1e-5)]; X.append(Q(b1,X[0]['a'],1e-7))
    for _ in range(n):
        g=[abs(X[k+1]['v']-X[k]['v'])*(X[k+1]['b']-X[k]['b']>1e-17) for k in range(len(X)-1)]; k=int(np.argmax(g)); p,q=X[k],X[k+1]; X.insert(k+1,Q((p['b']+q['b'])/2,(p['a']+q['a'])/2,max(1e-18,abs(p['a']-q['a'])/50)))
    k=int(np.argmax([abs(X[k+1]['v']-X[k]['v']) for k in range(len(X)-1)])); return dict(c=c,N=N,lo=X[k],hi=X[k+1],gap=X[k+1]['us']-X[k]['us'],db=X[k+1]['b']-X[k]['b'],all=[(x['b'],x['a'],x['us'],x['v'],x['s']) for x in X])
def go(cs,b0,b1,N,n,f):
    done={(round(d['c'],15),d['N']) for d in map(json.loads,open(f))} if os.path.exists(f) else set()
    th=sched(rgrid(N),-5.96e-5,1e-4); L=[(float(c),b0,b1,N,n,th) for c in cs if (round(float(c),15),N) not in done]
    with get_context('fork').Pool(8) as P,open(f,'a') as fh:
        for r in P.imap(JG,L): fh.write(json.dumps(r)+'\n');fh.flush();print('c %.8e N %d db %.1e b %.12e gap %.6f'%(r['c'],r['N'],r['db'],r['lo']['b'],r['gap']),*('\n   a %.16f u*-u0 %.7f v %.5f %s'%(q['a'],q['us'],q['v'],q['s']) for q in (r['lo'],r['hi'])),flush=True)
if __name__=='__main__': a=sys.argv; go(np.linspace(float(a[1]),float(a[2]),int(a[3])),float(a[4]),float(a[5]),int(a[6]),int(a[7]),a[8])
