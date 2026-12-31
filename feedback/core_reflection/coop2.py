"""Cooperativity modulo the shift: for each generator S=delta_y is there beta_y with K(x,y)+beta_y*(2 th Ch+lam C)(x) >= 0 for all x != y ?
Reports the largest x_max such that this holds for all y<x<=x_max. usage: keys "x1,x2,Lam" [n]"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from coop import *
def beta(x,K,q,lam,kmax,tol=1e-3,skip=1):
    n=len(x); h=np.gradient(np.log(x)); M=K/h[None,:]; v=2*q['th']*q['Ch']+lam(q['X'])[0]*q['C']; lo=np.full(n,-np.inf); hi=np.full(n,np.inf); sc=np.abs(v)
    idx=np.arange(n)
    for y in range(1,kmax):
        o=(abs(idx-y)>skip)&(idx<kmax); r=np.where(idx>y+skip,M[:,y],0.)[o]+tol; w=v[o]; p=w>1e-7; m=w<-1e-7
        lo[y]=(-r[p]/w[p]).max() if p.any() else -np.inf; hi[y]=(-r[m]/w[m]).min() if m.any() else np.inf
        if (r[~p&~m]<0).any(): lo[y]=np.inf
    return (lo<=hi)[1:kmax],lo,hi
def xmax(x,K,q,lam):
    n=len(x); a,b=2,n
    if beta(x,K,q,lam,n)[0].all(): return n
    while b-a>1:
        k=(a+b)//2
        if beta(x,K,q,lam,k)[0].all(): a=k
        else: b=k
    return a
if __name__=='__main__':
    lams=[tuple(float(v) for v in q.split(',')) for q in sys.argv[2].split()]; n=int(sys.argv[3]) if len(sys.argv)>3 else 200
    for key in sys.argv[1].split(','):
        c=CN(key); print('sol',key,'H %.3f'%c.H)
        for dd in np.arange(-1.5,c.H-1.5,.25):
            i=c.ph(dd); out=[]
            for L in lams:
                try: x,K,q=coop(c,i,step(*L),n); k=xmax(x,K,q,step(*L)); out.append('%.3f'%x[k-1]+('*' if k==n else ' ')+'(X %.2f)'%(x[k-1]/c.rc[i]))
                except Exception as E: out.append('singular')
            th=s=c.s.o.ev(np.geomspace(.03*c.rc[i],1,400))@c.s.th[i]; zc=np.where(th[1:]*th[:-1]<0)[0]; print('  d %+.2f rc %.4f zeros of th at %s | x_max:'%(dd,c.rc[i],np.round(np.geomspace(.03*c.rc[i],1,400)[zc],3)),' | '.join(out),flush=True)
