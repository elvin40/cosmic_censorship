"""Q in the label chart at y=0 (state (h(w),K(w)), K=0 on the first cone). F=K_y=w^-2 int_0^w theta^2 g. Q_lab/2 = p_K[F2]+DK[F2 theta+F1 theta_d]; p_K[k]=k(1)+DK[h_x(int_0^x k - x int_0^1 k)].
Consistency: d/dy of K(1): p_K[F]+DK[F theta] + (loss of the first ray))=0: p_K[F]+DK[F theta]+DK[h_x(1-x)]=0."""
from flow import *
from qsign import L as LM
def Fj(x,h,e):
    d=x[1];t,u=th(x,h),th(x,e);T=(t,u,0*t);q=mul(T,T);A=[np.r_[0,(z[1:]/x[1:])] for z in q];g=ex([cu(z,d) for z in A]);J=[cu(z,d) for z in mul(q,g)];F=tuple(np.r_[0,z[1:]/x[1:]**2] for z in J);return F,mul(F,T)
def Qlab(x,h,p,M):
    hx=np.gradient(h,x,edge_order=2);b,_=basis(x,M);d=x[1]
    def pK(k): c=cu(k,d);return k[-1]+p@(hx*(c-x*c[-1]))
    f=lambda e:(lambda r:2*(pK(r[0][2])+p@r[1][2]))(Fj(x,h,e))
    Q=np.diag([f(z) for z in b])
    for i in range(M):
        for j in range(i):Q[i,j]=Q[j,i]=(f(b[i]+b[j])-Q[i,i]-Q[j,j])/2
    F,Ft=Fj(x,h,0*h);chk=pK(F[0])+p@Ft[0]+p@(hx*(1-x))   # first cone removed: K(1;h)=y*F-part + K of the shifted, rescaled data
    T=np.array([th(x,z) for z in b]);w=np.full(len(x),d);w[[0,-1]]/=2;return Q,2*(T*w)@T.T,chk
if __name__=='__main__':
    D={**lines(),**{k:LM[k] for k in ('v','tanh.5','tanh.2','2steps','1-e-(v/.15)2')}}
    for nm,f in D.items():
        for s in (.5,.9,.99):
            x=np.linspace(0,1,301);h=f(x);h=h*EL.thr(x,h,1e-9)*s;p,K=grad(x,h);o=[]
            for q in (Qmat,Qlab):
                r=q(x,h,p,16);w,U=np.linalg.eigh(r[1]);T=U[:,1:]/np.sqrt(w[1:]);E=np.linalg.eigvalsh(T.T@r[0]@T);o.append('%.3f..%.1f neg %d'%(E[0],E[-1],(E<0).sum()))
            print(nm,s,'K %.3f'%K,'r-chart',o[0],'| label chart',o[1],'check %.1e'%r[2],flush=True)
