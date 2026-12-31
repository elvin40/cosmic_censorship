"""T2: at all labels (y,v): e1=kappa/(2(e^K-1)) [E], c2=sigma W_ss'/W_s' (concavity of lambda in s^2 iff >=0), c1=s W_ss/W_s (in s), f=lambda kappa/(2 K2) [F on the line]. W=1-e^{-K}."""
import sys;sys.path[:0]=['../ratio'];from two import *
import json,data as RD
from multiprocessing import get_context
def job(z):
    k,x,N=z
    try:
        if x<.05 and k[:4]!='ref_' and k[:3] not in('pow','log'): c,ex=RD.centre(k,x);v=RD.grid(k,N,c,x,ex)
        else: v=RD.grid(k,N)
        h=RD.L[k][1](v+1e-300);t=thr(v,h);h=h*t*(1-x);e=min(1e-3,x*3e-2);o=[]
        for q in (1-e,1,1+e): c,K,kk=resp(v,q*h,(q*h)[None]);assert c==0;o.append((K,2*kk[0]))
        _,_,k0=resp(v,0*v,h[None]);J=np.arange(N//20,N);U=np.triu(np.ones((N,N),bool))[:,J];K=o[1][0][:,J];ka=o[1][1][:,J];m=U&(K>1e-5)
        g=[np.exp(-o[i][0][:,J])*o[i][1][:,J] for i in range(3)]   # s dW/ds
        with np.errstate(all='ignore'):
            E=np.where(m,ka/2/np.expm1(K),9);D=np.where(m,(g[2]-g[0])/2/e/g[1],9)   # d log(sW_s)/dlog s ; c1=D-1, c2=(D-2)/2
            F=np.where(m,g[1]/2/k0[0][:,J],9)
        r=dict(z=z,Kmax=float(K.max()))
        for n,A in (('E',E),('c1',D-1),('c2',(D-2)/2),('F',F)): i,j=np.unravel_index(A.argmin(),A.shape);r[n]=[float(A[i,j]),float(v[i]),float(v[J[j]]),float(K[i,j])]
        return r
    except Exception as e: return dict(z=z,err=repr(e)[:150])
if __name__=='__main__':
    R=[]
    with get_context('fork').Pool(8) as p,open('chain.jsonl','w') as fh:
        for r in p.imap_unordered(job,[(k,x,N) for N in (201,401) for x in (.7,.3,.1,.01,.001) for k in RD.L]): R.append(r);fh.write(json.dumps(r)+'\n')
    G=[r for r in R if 'E' in r];print(len(R),len(G),[r for r in R if 'err' in r][:3])
    for N in (201,401):
        for q in ('E','c1','c2','F'):
            S=sorted((r for r in G if r['z'][2]==N),key=lambda r:r[q][0]);print(N,q,'number below bound',sum(r[q][0]<(1 if q in 'EF' else 0)-1e-6 for r in S),[(r['z'][:2],['%.4g'%a for a in r[q]]) for r in S[:4]])
