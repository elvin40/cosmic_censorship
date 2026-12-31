"""(V) and G>=S/(v-y) near the threshold and in the class of ATOMS 3.2: min over labels at two grids; lines of near.py, eps>=1e-6"""
from near import *
def V(KK,S,N,v):
    i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];E=np.exp(-KK[:,0]);w0=-np.expm1(-KK[:,0]);w1=E*KK[:,1];w2=E*(KK[:,2]-KK[:,1]**2/2);dv=v[None]-v[i]
    M=(j>=i+6)&(i>=4)&(w0>1e-5)&(S[:,0]>1e-5*dv)
    with np.errstate(all='ignore'): r=S[:,1]/S[:,0];q=np.where(M,(2*w2-w1*r+w0*r*r/2)/(2*abs(w2)+abs(w1*r)+w0*r*r/2)/w0,1e9)
    a=np.unravel_index(q.argmin(),q.shape);return [round(float(q[a]),4),round(float(v[2*a[0]]),4),round(float(v[a[1]]),4)]
if __name__=='__main__':
    for k in (0,1,2,4,5):
        h=prof(k);vc=critray(h)
        for q in (0,1):
            for N in (301,601):
                v,vp=sinhgrid(1.,N,vc,2e-4,.7);H=h(v)-h(v[:1]);s=thr(v,vp,H,1e-12);D=dire(q,k)(v);D=D-D[0];D=D/np.ptp(D)*np.ptp(H)*s;o=[]
                for e in (.1,1e-2,1e-4,1e-6):
                    KK,SS,Kc,c=run(v,vp,ser(s*(1-e)*H,D,0*H));o.append((e,V(KK,SS,N,v)))
                print(k,q,N,o,flush=True)
