"""(P) at interior labels: Taylor coefficients in sigma=s^2 of w=1-lambda, orders 1..12, stored minimizers and far-ray data; and the ratio S/(K2^2/2) for h=1-(1-v)^n."""
from radv import *
import far
from s4k import expn
def coef(v,vp,h,M=13):
    H=np.zeros((M,len(v)));H[0]=h;KK,SS,Kc,c=runK(v,vp,H,np.zeros_like(H),True,True);W=np.zeros_like(KK)
    for a in range(len(KK)): expn(KK[a],W[a],2*a,len(v),-1.)
    return -W
def low(W,v,vm=0.):
    N=len(v);i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];M=(j>=i+10)&(i>=6)&(v[None]>vm)&(W[:,1]>1e-13*W[:,1].max());o=[]
    for n in range(2,W.shape[1]):
        with np.errstate(all='ignore'): z=np.where(M,W[:,n]/W[:,1]**n,1e9)
        k=np.unravel_index(np.argmin(z),z.shape);o.append((n,float('%.3g'%z[k]),float('%.3g'%v[2*k[0]]),float('%.3g'%v[k[1]])))
    return o
if __name__=='__main__':
    best={}
    for fn,gr,pr,vm in (('radv.jsonl',grid,lambda b,x,v:prof(b,x,v),0),('far.jsonl',far.gridf,lambda b,x,v:prof(b,x,np.minimum(far.smooth(v),1.)),10.)):
        for l in open(fn):
            r=json.loads(l);b=r['id'][0];a=[]
            for N in (241,481):
                v,vp=gr(b,N);h=pr(b,np.array(r['x']),v);h=(h-h[0])/np.ptp(h);a.append(low(coef(v,vp,h*thr(v,vp,h,1e-5)),v,vm))
            for p,q in zip(*a):
                u=max(p[1],q[1]);k=(fn,p[0])
                if u<best.get(k,(9e9,))[0]: best[k]=(u,p,q,b)
    for k in sorted(best): print(k,best[k],flush=True)
    for n in (1,2,6,12,40):
        x=np.linspace(0,1,20001)[:-1];xm=1-x   # h=-(1-v)^n: P0(u)=R^(2n+1)[1/(2n+1)-1/(n+1)^2]
        c=1/(2*n+1)-1/(n+1)**2;K2=c/(2*n);S=.5*c*c/(4*n+1);print('n',n,'S/(K2^2/2) = %.4f'%(S/(K2**2/2)))
