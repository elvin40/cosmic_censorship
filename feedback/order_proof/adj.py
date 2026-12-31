"""Check of the adjoint formula: -delta r(Y,V)=int_{y=0} r* A dv - 2 iint r r* chi_y chi_v. r* solved backward (Goursat) on v>=Y from r*=0, phi*=0, omega*=-1/(2r(Y,V)); compared with r*=lambda*int_y^Y w dy', w = source weights from wt.fwd."""
from two import *;from wt import fwd
def back(v,h0):
    N=len(v);T={k:np.zeros((N,N)) for k in ('K','h','r','phi','g','C')};h=h0.copy();K=np.zeros(N);B=np.zeros((5,N));B2=np.zeros((5,N))
    for i in range(N-1):
        d=v[i+1]-v[i];geo(v,h,K,i,N,*B);
        for k,q in (('K',K),('h',h),('r',B[0]),('phi',B[1]),('g',B[3])): T[k][i]=q
        T['C'][i]=np.exp(-K[i]);hp=h+d*B[4]*B[2];Kp=K+d*B[4];geo(v,hp,Kp,i+1,N,*B2);h[i+1:]+=d*(B[4]*B[2]+B2[4]*B2[2])[i+1:]/2;K[i+1:]+=d*(B[4]+B2[4])[i+1:]/2
    return T
def rstar(v,T,Y,V):
    r=T['r'];lam=np.exp(-T['K']);om=.5*np.log(4*T['g']*lam*T['C']+1e-300);ph=T['phi'];n=V-Y
    R=np.zeros((Y+1,n+1));O=np.zeros_like(R);P=np.zeros_like(R);O[Y]=O[:,n]=-.5/r[Y,V]
    for i in range(Y-1,-1,-1):
        for q in range(n-1,-1,-1):
            j=Y+q;a,b=v[i+1]-v[i],v[j+1]-v[j];c=lambda X:(X[i,j]+X[i+1,j]+X[i,j+1]+X[i+1,j+1])/4
            dy=lambda X:(X[i+1,j]+X[i+1,j+1]-X[i,j]-X[i,j+1])/2/a;dv=lambda X:(X[i,j+1]+X[i+1,j+1]-X[i,j]-X[i+1,j])/2/b;dd=lambda X:(X[i+1,j+1]-X[i+1,j]-X[i,j+1]+X[i,j])/a/b
            rc,ry,rv,py,pv,pp,oo=c(r),dy(r),dv(r),dy(ph),dv(ph),dd(ph),dd(om);W=4*np.exp(2*c(om))/4
            def res(x):
                R[i,q],O[i,q],P[i,q]=x;S=lambda X:(X[i,q]+X[i+1,q]+X[i,q+1]+X[i+1,q+1])/4;Sy=lambda X:(X[i+1,q]+X[i+1,q+1]-X[i,q]-X[i,q+1])/2/a;Sv=lambda X:(X[i,q+1]+X[i+1,q+1]-X[i,q]-X[i+1,q])/2/b;Sd=lambda X:(X[i+1,q+1]-X[i+1,q]-X[i,q+1]+X[i,q])/a/b
                ryv=dd(r);return np.array([Sd(R)*rc+Sy(R)*rv+Sv(R)*ry+S(R)*ryv+W*S(O)/2, Sd(R)+rc*Sd(O)+S(R)*oo+S(R)*py*pv+rc*(Sy(P)*pv+py*Sv(P)), rc*Sd(P)+S(R)*pp+Sy(R)*pv+ry*Sv(P)+Sv(R)*py+rv*Sy(P)])
            f0=res(np.zeros(3));M=np.array([res(e)-f0 for e in np.eye(3)]).T;res(np.linalg.solve(M,-f0))
    return R
if __name__=='__main__':
    for nm,x in (('one',.9),('two',.95),('lin',.9)):
        for N in (41,81,161):
            v=np.linspace(0,3,N);h=FAM[nm](v);h=h*x*thr(v,h);Y,V=(N-1)//2,N-1;T=back(v,h);R=rstar(v,T,Y,V);W=(3*V//4+Y//4,V-(V-Y)//4);out=[]
            for j in ((Y+V)//2,V-(V-Y)//4):
                src=np.array([(i,j) for i in range(Y+1)]);k=fwd(v,h,src,Y);l=np.exp(-T['K'][Y])*k;dr=np.sum((l[:,Y+1:V+1]+l[:,Y:V])/2,1)*(v[1]-v[0])   # -delta r(Y,V) per unit e at node
                lam=np.exp(-T['K'][:Y+1,j]);w=dr/(v[1]-v[0])**2      # density in dy dv; e=theta_chi^2=A/lam^2 -> weight on A: w/lam^2
                wa=w/lam**2;i0=0;al=wa.sum()*(v[1]-v[0]);out.append('v=%.2f r*(0,v): weights %.6f Goursat %.6f'%(v[j],al,R[0,j-Y]))
            print(nm,x,N,*out,'min r* %.2e'%R[:-1,1:-1].min(),flush=True)
