"""largest jump of v (label of the critical ingoing ray) in i at fixed j on a fixed grid. args j0 j1 nj N nbis i0 i1 file"""
from fix import *; import json,os
from multiprocessing import get_context
def J(a):
    j,N,n,i0,i1=a; r=fgrid(N); r=r[r<6.6]; rc=grid(8.,800); A=2.5; c=pt(i0,j)
    while run(rc,data(c,A,rc),NS,.9,False)[0]!=1: A*=1.01
    Q=lambda i,A:(lambda q:dict(i=i,us=float(q['us']),v=float(q['v']),A=float(q['lo']),s=pr(q)))(tune(pt(i,j),r,A*(1-1e-3),A*(1+1e-3)))
    lo=Q(i0,A/1.005); hi=Q(i1,lo['A']*(1+(i1-i0)*.55)); X=[lo,hi]
    for _ in range(n):                                          # split the interval with the largest change of u*
        k=max(range(len(X)-1),key=lambda k:abs(X[k+1]['v']-X[k]['v'])*(X[k+1]['i']-X[k]['i']>1e-9)); X.insert(k+1,Q((X[k]['i']+X[k+1]['i'])/2,(X[k]['A']+X[k+1]['A'])/2))
    k=max(range(len(X)-1),key=lambda k:abs(X[k+1]['v']-X[k]['v'])); lo,hi=X[k:k+2]
    return dict(j=j,N=N,lo=lo,hi=hi,gap=hi['us']-lo['us'],di=hi['i']-lo['i'],all=[(x['i'],x['A'],x['us'],x['v']) for x in X])
if __name__=='__main__':
    a=sys.argv; f=a[8]; done={(round(d['j'],12),d['N']) for d in map(json.loads,open(f))} if os.path.exists(f) else set()
    L=[(float(j),int(a[4]),int(a[5]),float(a[6]),float(a[7])) for j in np.linspace(float(a[1]),float(a[2]),int(a[3])) if (round(float(j),12),int(a[4])) not in done]
    with get_context('fork').Pool(8) as P,open(f,'a') as fh:
        for r in P.imap_unordered(J,L):
            fh.write(json.dumps(r)+'\n');fh.flush(); print('j %.7f N %d di %.1e i %.10f gap %.5f'%(r['j'],r['N'],r['di'],r['lo']['i'],r['gap']),'\n  ',r['lo']['s'],'\n  ',r['hi']['s'],flush=True)
