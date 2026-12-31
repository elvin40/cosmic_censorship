"""Separated shells: log-slope d ln|F| / d ln A1 of the threshold curve; slope > 1 at some A1 gives a ray with re-entrant dispersal."""
import numpy as np, json, sys
from multiprocessing import Pool
from shells import bis,out,F,ops
C={'far':dict(R=3.4,r1=1.,w1=.25,r2=2.5,w2=.22),'mid':dict(R=2.7,r1=1.,w1=.22,r2=1.9,w2=.2),'thin':dict(R=2.3,r1=1.,w1=.22,r2=1.8,w2=.11)}
fr=[.3,.31,.6,.61,.8,.81]+[z for e in(1e-1,3e-2,1e-2,3e-3,1e-3,3e-4,1e-4,3e-5) for z in(1-e,1-.8*e)]
def T(a): k,N=a;p=C[k];return bis(lambda c:out(c,0,N,p),0,4,30),bis(lambda c:out(0,c,N,p),0,2,26)
if __name__=='__main__':
    N=int(sys.argv[1]);ops(N);res={}
    with Pool(8) as pool:
        th=pool.map(T,[(k,N) for k in C])
        for (t1,t2),k in zip(th,C):
            x=pool.map(F,[(q*t1,s,N,C[k],1.6*t2,26) for q in fr for s in(1,-1)],chunksize=1)
            res[k]=dict(P=C[k],A1s=t1,A2s=t2,F=x);json.dump(res,open('shells2_N%d.json'%N,'w'))
            print(k,'A1*=%.8f A2*=%.8f'%(t1,t2))
            for s in(1,-1):
                z=sorted([(a,abs(f)) for a,g,f in x if g==s])
                print(' sign',s,' '.join('%.5f:%.5f(%+.2f)'%(z[i][0]/t1,z[i][1]/t2,np.log(z[i+1][1]/z[i][1])/np.log(z[i+1][0]/z[i][0])) for i in range(0,len(z),2)),flush=True)
