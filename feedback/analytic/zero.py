"""Taylor coefficients at zero amplitude, x = sigma/sigma*(line). K = sum K_n x^n, W = 1-exp(-K) = sum W_n x^n, every arriving ray.
Per line and grid: smallest n*K_n and n*W_n relative to the largest n*K_n (n*W_n) of the same ray, rays with K>1e-4 at x=.5; coefficients on the last ray; ratio test. zero_N.npz keeps all coefficients (skip if done)."""
import numpy as np,os,sys,ser,ev_lines as EL,dn
from multiprocessing import get_context
M=41
def lines():
    d=dict(EL.L());G=EL.G
    for k in range(100,112): d['r%d'%k]=(4.,EL.multi(k,n=12))
    d['steep']=(3.,lambda r:np.tanh((r-1.2)/.08)*np.exp(-(r/2.2)**8));d['osc']=(3.,lambda r:np.cos(12*r)*np.exp(-(r/1.5)**2))
    d['dbl']=(5.2,lambda r:G(r,1,.3)+.3*G(r,3.4,.3));d['shell']=(3.,lambda r:G(r,1.5,.1));d['two']=(4.,lambda r:G(r,.5,.1)+G(r,1.6,.12)-G(r,2.6,.1))
    return d
def job(a):
    k,N=a;f='zero_%s_%d.npz'%(k,N)
    if not os.path.exists('out/'+f):
        R,g=lines()[k];v=np.linspace(0,R,N);h=g(v+1e-300);h=h*EL.thr(v,h,1e-9);C,_=ser.run(v,ser.zero(v,h,M),True,N-1);np.savez('out/'+f,v=v,C=C,h=h)
    z=np.load('out/'+f);v,C=z['v'],z['C'];W=-ser.expm(C);W[:,0]=0;n=np.arange(M);ok=np.where((C*.5**n).sum(1)>1e-4)[0];s='%-8s %d'%(k,N)
    for A,nm in ((C,'K'),(W,'W')):
        q=(A*n)[ok][:,1:]/np.abs(A*n)[ok].max(1)[:,None];i=np.unravel_index(np.argmin(q),q.shape);s+=' | %s min %.2e (v %.2f n %d) neg %d'%(nm,q[i],v[ok[i[0]]],i[1]+1,(q<-1e-10).sum())
    A=C[-1];s+=' | n K_n last ray: '+' '.join('%.3g'%(A[m]*m) for m in (1,2,3,5,8,12,20,30,40))+' | n W_n: '+' '.join('%.3g'%(W[-1,m]*m) for m in (1,2,3,5,8,12,20,30,40));return s
if __name__=='__main__':
    os.makedirs('out',exist_ok=True)
    with get_context('fork').Pool(5) as P:
        for r in P.imap(job,[(k,N) for N in map(int,sys.argv[1:]) for k in lines()]): print(r,flush=True)
