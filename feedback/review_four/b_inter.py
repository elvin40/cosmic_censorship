"""Small strong inner region (radius e) plus an outer pulse of amplitude z, both signs. For z>>inner contribution, sqrt S = |z'| +- (cross term) + (inner term)/(2|z'|), so convexity needs the cross term to be affine in the inner data.
Full Hessian of S at every label in a span of inner functions and outer functions. Reported: min over labels of 1-g^T H^{-1} g/(2S) (convex iff H>0 and this >=0), and smallest eigenvalue of H relative to the largest. Columns by z/z* (own threshold of the outer pulse)."""
from s4 import *;import sys;from multiprocessing import get_context
def data(v,e):
    x=v/e;I=[np.exp(-((x-a)/w)**2) for a,w in ((.3,.12),(.45,.15),(.6,.12),(.8,.15))]+[np.cos(np.pi*x)*np.exp(-x**6)];return I
def job(a):
    e,f,q,c,w,N=a;v,vp=sinhgrid(1.,N,0.,e/3,.75);I=data(v,e);rng=np.random.default_rng(q);co=rng.normal(size=5);h1=sum(p*i for p,i in zip(co,I));h1=h1-h1[0];O=np.exp(-((v-c)/w)**2);t1=thr(v,vp,h1,1e-6);tz=thr(v,vp,O,1e-4);h1=h1*t1*f;out=[]
    B=[t1*b*.1 for b in I]+[tz*.1*O,tz*.1*np.exp(-((v-c-.05)/w)**2)];n=len(B)
    for z in (-.8,-.5,-.25,-.1,-.03,.03,.1,.25,.5,.8):
        h=h1+z*tz*O;R=[run(v,vp,ser(h,b,0*h)) for b in B]
        if R[0][3]!=-1: out.append((z,np.nan,0,0,np.nan));continue
        S=R[0][1][:,0];g=np.array([r[1][:,1] for r in R]);H=np.zeros((n,n)+S.shape)
        for i in range(n):
            H[i,i]=2*R[i][1][:,2]
            for j in range(i): H[i,j]=H[j,i]=run(v,vp,ser(h,B[i]+B[j],0*h))[1][:,2]-R[i][1][:,2]-R[j][1][:,2]
        bi=(np.nan,0,0,np.nan);m=1e9
        for k in range(2,(N-1)//2-3,max(1,N//120)):
            for j in range(2*k+max(4,N//40),N,max(1,N//60)):
                if v[2*k]<1.2*e or v[j]<c-w or S[k,j]<=1e-4*S[k].max(): continue
                Hk=H[:,:,k,j];w1,U=np.linalg.eigh(Hk);y=U.T@g[:,k,j];ok_=w1>1e-9*w1[-1];G=1-(y[ok_]**2/w1[ok_]).sum()/2/S[k,j]
                if w1[0]<-1e-9*w1[-1]: G=min(G,-1-abs(w1[0]/w1[-1]))
                if G<m: m=G;bi=(G,v[2*k],v[j],w1[0]/w1[-1])
        out.append((z,*bi))
    return a,out
if __name__=='__main__':
    J=[(e,f,q,c,w,N) for N in (241,481) for q in (0,1) for e,c,w in ((.1,.5,.1),(.03,.5,.1),(.1,.3,.05)) for f in (.5,.95,.999)]
    with get_context('spawn').Pool(6) as P:
        for a,o in P.imap(job,J): print('e %g f %g inner %d outer (%g,%g) N %d |'%(a[0],a[1],a[2],a[3],a[4],a[5]),'  '.join('%+.2f: %.2e (%.2f,%.2f)'%q[:4] for q in o),flush=True)
