"""Weights: response of K(Y,V) to an arbitrary positive source e(y,w)=theta_chi^2 (not required to satisfy a field equation): D = sum w e. Reverse mode of two.per (Heun)."""
from two import *
@nb.njit(cache=True,error_model='numpy')
def fwd(v,h0,src,Y,muth=.995):
    # src: list of (stage1 cone index i, w index) pairs; unit e there on BOTH the stage-1 at i and stage-2 at i (half weights each automatically). returns k(Y,:) per source
    m=len(src);N=len(v);h=h0.copy();K=np.zeros(N);a=np.zeros((m,N));k=np.zeros((m,N));e=np.zeros(N)
    B1=np.zeros((5,N));B2=np.zeros((5,N));k1=np.zeros(N);f1=np.zeros(N);k2=np.zeros(N);f2=np.zeros(N)
    for i in range(Y):
        d=v[i+1]-v[i]
        geo(v,h,K,i,N,B1[0],B1[1],B1[2],B1[3],B1[4]);hp=h+d*B1[4]*B1[2];Kp=K+d*B1[4];geo(v,hp,Kp,i+1,N,B2[0],B2[1],B2[2],B2[3],B2[4])
        for c in range(m):
            if src[c,0]>i+1: continue
            if src[c,0]==i: e[src[c,1]]=1.
            per(v,h,a[c],K,k[c],i,N,B1[0],B1[1],B1[2],B1[3],B1[4],e,k1,f1);e[:]=0.
            if src[c,0]==i+1: e[src[c,1]]=1.
            per(v,hp,a[c]+d*f1,Kp,k[c]+d*k1,i+1,N,B2[0],B2[1],B2[2],B2[3],B2[4],e,k2,f2);e[:]=0.
            for j in range(i+1,N): a[c,j]+=d*(f1[j]+f2[j])/2;k[c,j]+=d*(k1[j]+k2[j])/2
        for j in range(i+1,N): h[j]+=d*(B1[4,j]*B1[2,j]+B2[4,j]*B2[2,j])/2;K[j]+=d*(B1[4,j]+B2[4,j])/2
    return k
if __name__=='__main__':
    N=81;v=np.linspace(0,3,N);src=np.array([(i,j) for i in range(N-1) for j in range(i+1,N)])
    for nm in ('one','two','core','ker','lin','steps'):
        f=FAM[nm](v);s0=thr(v,f)
        for x in (.5,.9,.99,.999):
            for Y in (N//4,N//2,N*3//4,N-1):
                k=fwd(v,f*s0*x,src,Y);out=[]
                for V in sorted({Y,(Y+N-1)//2,N-1}):
                    w=k[:,V];neg=w<-1e-12*w.max();q=src[np.argmin(w)] ;out.append('V=%.2f min/max %.1e negshare %.3f at y=%.2f w=%.2f'%(v[V],w.min()/w.max(),-w[neg].sum()/np.abs(w).sum(),v[q[0]],v[q[1]]))
                print(nm,x,'Y=%.2f'%v[Y],' | '.join(out),flush=True)
