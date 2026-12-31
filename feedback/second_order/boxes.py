"""Size of the full bilinear kernel of log omega (temporal gauge, geodesic observers), all D1,D2, both signs."""
import numpy as np,sys
from kernel import *
def temporal(H,k):
    x=np.zeros(4,complex); x[0]=-H[0,0]/(2j*k[0])
    for i in(1,2,3): x[i]=-(H[0,i]+1j*k[i]*x[0])/(1j*k[0])
    return H+1j*(np.outer(k,x)+np.outer(x,k))
def M(p,A,q,B):
    k=p+q; H=temporal(h2(p,A,q,B),k); r=parts(p,A,q,B)
    tot=r[1]+r[2]-0.5j*k[0]*(L@H@L); f=lambda p,A:-(0.5j*p[0]*(L@A@L))/(1j*p@L)
    return tot/(1j*(k@L))-f(p,A)*f(q,B)
def f1(p,A): return -(0.5j*p[0]*(L@A@L))/(1j*p@L)
def M2(p,A,q,B):
    """M minus the phase displacement: wave evaluated at the displaced ray with its corrected eikonal phase"""
    pq=p@eta@q; x1,_=dx(p,A); x2,_=dx(q,B); qu=eta@q; pu=eta@p
    c2=1j*(q@x1+(qu@A@qu)/(2j*pq))*f1(q,B); c1=1j*(p@x2+(pu@B@pu)/(2j*pq))*f1(p,A)
    return M(p,A,q,B)-c1-c2
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); out=[]
    for _ in range(n):
        R=rng.choice([1.,2.,4.]) # log-range in decades
        P1,D1,P2,D2=10**rng.uniform(-R,R,4); f=rng.uniform(0,2*np.pi); sg=rng.choice([1,-1])
        a,b=rng.uniform(0,np.pi,2)
        p,A=wave(P1,D1,0,1,a);q,B=wave(P2,D2,f,sg,b)
        r1,r2=(P1+D1)/2,(P2+D2)/2; k=p+q
        dres=abs(k@L)/(D1+D2); d0=abs(k[0])/(r1+r2)
        ct=(p[1:]@q[1:])/(r1*r2); dpar=np.sqrt(max(1-abs(ct),1e-30)/2)
        w=np.sqrt((P1+D1)*D1*P1+0)/r1**1.5*0+ (np.sqrt(P1*D1)/r1)*(np.sqrt(P2*D2)/r2)  # sqrt(log-box volume)/rho^{3/2}: sin(th1) sin(th2)
        out.append([R,sg,P1,D1,P2,D2,f,abs(M2(p,A,q,B)),w,dres,d0,dpar])
    o=np.array(out); np.savez_compressed(f"boxes_{sys.argv[1]}.npz",o=o)
    v=o[:,7]*o[:,8]*np.minimum(1,o[:,9])*np.minimum(1,o[:,10])*o[:,11]
    raw=o[:,7]*o[:,8]
    ratio=np.log10((o[:,2]+o[:,3])/(o[:,4]+o[:,5])); 
    for sg in(1,-1):
        for R in(1,2,4):
            m=(o[:,0]==R)&(o[:,1]==sg); print("sign",sg,"decades",R,"max desing",v[m].max(),"99%",np.quantile(v[m],.99),"raw 99%",np.quantile(raw[m],.99))
        for lo in range(0,8):
            m=(abs(ratio)>=lo)&(abs(ratio)<lo+1)&(o[:,1]==sg); 
            if m.sum()>20: print("   freq ratio 10^",lo,"max desing",v[m].max(),"99.9%",np.quantile(v[m],.999),m.sum())
    i=np.argsort(-v)[:6]; print(np.round(o[i],5)); 
