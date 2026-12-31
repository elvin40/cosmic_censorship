"""K4 on [0,1]: K4 = t1+t2+t3+t4 with t1=-int rho^-2 K2(y,y)P, t2=2 int rho^-3 P int K2(y,w), t3=int rho^-2 int th0^2(G2-K2), t4=2 int rho^-2 int th0 th1 (REDSHIFT (5.2)). Check against jet evolution; smallest eigenvalue of each Hessian at h, relative to K2(h)*Hess K2."""
from gauge import *
def terms(v,h):
    N=len(v);d=v[1]-v[0];cu=lambda f:np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2)*d]);k=np.zeros((N,N));T0=np.zeros((N,N));P=np.zeros((N,N));Gm=np.zeros((N,N))
    for i in range(N-1):
        x=v[i:]-v[i];x[0]=1;m=cu(h[i:])/x;m[0]=h[i];t=h[i:]-m;p=cu(t*t);T0[i,i:]=t;P[i,i:]=p;q=p/x**2;q[0]=0;k[i,i:]=q;u=t*t/x;u[0]=0;Gm[i,i:]=cu(u)
    c=lambda A:np.vstack([np.zeros(N),np.cumsum((A[1:]+A[:-1])/2,0)*d]);K=c(k);h1=c(k*T0);o=np.zeros((4,N))
    for i in range(N-2):
        x=v[i:]-v[i];x[0]=1;av=lambda f:np.r_[f[0],(cu(f)/x)[1:]];a=h1[i,i:];Kw=K[i,i:];t1=a-av(a)+av(Kw*h)[:0].sum() if 0 else a-av(a)+av(Kw*h[i:])-av(h[i:])*av(Kw);t=T0[i,i:];R=1-v[i]
        o[:,i]=np.array([-Kw[0]*P[i,-1],2*P[i,-1]/R*cu(Kw)[-1],cu(t*t*(Gm[i,i:]-Kw))[-1],2*cu(t*t1)[-1]])/R**2
    return (o[:,1:]+o[:,:-1]).sum(1)/2*d,K[-1,-1]
if __name__=='__main__':
    for N in (101,201,401):
        v=np.linspace(0,1,N);h=np.sin(3*v)+.4*np.cos(9*v);t,K=terms(v,h);s=[run(v,e*h,0*h)[0][-1] for e in (.05,.1)];print('check',N,'K4 sum %.6f evolution %.6f; terms'%(t.sum(),((s[1]/.01-s[0]/.0025)/.0075)),t,flush=True)
    for N in (81,161):
        v=np.linspace(0,1,N);B=np.array([np.cos(np.pi*i*v) for i in range(1,11)]);n=len(B)
        for nm,h in (('sin3',np.sin(3*v)),('osc',np.cos(9*v)),('step',np.tanh(12*(v-.5))),('edge',np.exp(6*(v-1))),('early',np.exp(-(v/.15)**2))):
            def second(d): a=[terms(v,h+s*d) for s in (-2,-1,0,1,2)];q=np.array([np.r_[z[0],z[0].sum()] for z in a]);return (-q[0]+16*q[1]-30*q[2]+16*q[3]-q[4])/12
            k2=lambda d:terms(v,d)[1];S={(i,j):np.r_[second(B[i]+(B[j] if i!=j else 0)),2*k2(B[i]+(B[j] if i!=j else 0))] for i in range(n) for j in range(i+1)};X=np.zeros((6,n,n))
            for i in range(n):
                X[:,i,i]=S[i,i]
                for j in range(i): X[:,i,j]=X[:,j,i]=(S[i,j]-S[i,i]-S[j,j])/2
            w,U=np.linalg.eigh(X[5]);P=U/np.sqrt(w)/np.sqrt(k2(h));print(N,nm,'min eig of Hess (t1,t2,t3,t4,K4)/(K2 Hess K2):',' '.join('%.3f'%np.linalg.eigvalsh(P.T@X[z]@P)[0] for z in range(5)),flush=True)
