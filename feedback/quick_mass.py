"""Is the black-hole mass a nondecreasing function of the amplitude? Reference code (refcode/ref.py), passes through marginally trapped spheres.
For each amplitude s above threshold t: on every cone, outermost sphere with 2m/r>=1 (apparent horizon); M(s) = largest r/2 over cones, and the cone/ray where reached.
Also m on the outermost active ray of the last cone (mass still inside the domain)."""
import sys,os,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/refcode')
from lines import *
def mass(v,vp,h):
    A,E,C,T,last,n=go(v,vp,h,store=2);best=0.;where=(-1,-1);H=A.shape[0]
    for c in range(min(H,last//2+1)):
        na=int(C[c,7]) if np.isfinite(C[c,7]) else 0;r=A[c,1,0,:na];m=A[c,3,0,:na];j=np.where((r>0)&(2*m>=r))[0]
        if len(j) and r[j[-1]]/2>best: best=r[j[-1]]/2;where=(c,int(j[-1]))
    c=min(H-1,last//2);na=int(C[c,7]);return best,where,float(A[c,3,0,na-1]),last,n,float(np.nanmax(C[:,8]))
if __name__=='__main__':
    N=int(sys.argv[1]);out=open('quick_mass_%d.jsonl'%N,'a')
    for name in ('one pulse','two opposite','packet','far shells'):
        R,f=B[name][:2];v,vp=lin(R,N);h=f(np.maximum(v,1e-12));t=thr(v,vp,h,1e-10);Ms=[]
        d=np.r_[10**np.linspace(-3,0,19),1.5,2,3]
        for x in d:
            M,w,mo,last,n,cm=mass(v,vp,t*(1+x)*h);Ms.append(M);out.write(json.dumps(dict(name=name,N=N,t=t,d=float(x),M=M,where=w,m_out=mo,last=int(last),n=int(n),c=cm))+'\n');out.flush()
        Ms=np.array(Ms);ok=Ms>0;print(name,'N',N,'thr %.8f'%t,'\n  d   :',' '.join('%.3g'%x for x in d),'\n  M_AH:',' '.join('%.4f'%x for x in Ms),'\n  nondecreasing:',bool(np.all(np.diff(Ms[ok])>=0)),' slope log M / log d (d<0.03): %.3f'%np.polyfit(np.log(d[ok&(d<.03)]),np.log(Ms[ok&(d<.03)]),1)[0] if (ok&(d<.03)).sum()>2 else '',flush=True)
