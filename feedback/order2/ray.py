"""(a) Ray datum: I at arrival = A + X, A = 1/2 D(K_ray)[zeta] (the response if the ray datum is multiplied by a factor), X = effect of the change of zeta other than scaling. f=h.
(b) Comparison solution with D suppressed (IDEAS 2.2.1): ratio full response / gravitational response."""
import sys;sys.path[:0]=['../order_proof','../review_scan','../refcode']
import numpy as np,red,two,ref,numba as nb
@nb.njit(cache=True,error_model='numpy')
def grav(v,h0,x0):
    N=len(v);h=h0.copy();x=x0.copy();K=np.zeros(N);I=np.zeros(N);b=np.zeros(N);o=np.zeros(N);z=np.zeros(0)
    def f(h,K,I,x,i,dI):
        d=np.zeros((5,N));p=np.zeros((3,N));red.rhs(v,h,K,I,b,x,z,i,N,d[0],d[1],d[2],d[3],d[4],p)
        # own evaluation: source + theta^2 I + zeta^2 S
        lp=np.exp(-K[i]);C=lp;r=0.;ph=0.;Gi=0.;L=0.;q0=0.;g0=1.;Z=0.;p0=h[i];n0=C;s=0.;f0=0.;t=0.;f1=0.
        for j in range(i+1,N):
            e=(v[j]-v[j-1])/2;l=np.exp(-K[j]);dr=e*(l+lp);r+=dr;ph+=dr*(h[j]+h[j-1])/2;pj=ph/r;th=h[j]-pj;q=th*th/r;L+=dr*(q+q0)/2;g=np.exp(L);Gi+=dr*(g+g0)/2;nu=C*Gi/r;Nn=Gi/r/g
            Z+=(nu+n0)/2*(pj-p0);a=nu*l*th*th*I[j];s+=e*(a+f0)*(2/3 if j==i+1 else 1.);c=l*I[j]/nu
            if j==i+1: f1=C*I[i]/C
            t+=e*(c+f1);dI[j]=p[0,j]+(s+Z*Z*t)/(Nn*r*r);lp=l;q0=q;g0=g;p0=pj;n0=nu;f0=a;f1=c
        return d
    for i in range(N-1):
        d=v[i+1]-v[i];i1=np.zeros(N);i2=np.zeros(N);a=f(h,K,I,x,i,i1);c=f(h+d*a[0],K+d*a[1],I+d*i1,x+d*a[4],i+1,i2)
        for j in range(i+1,N): h[j]+=d*(a[0,j]+c[0,j])/2;K[j]+=d*(a[1,j]+c[1,j])/2;x[j]+=d*(a[4,j]+c[4,j])/2;I[j]+=d*(i1[j]+i2[j])/2
        o[i+1]=I[i+1]
    return o
def A_ray(vv,vp,h,js):
    A,E,C,T,last,n=ref.go(vv,vp,h,store=2);o=[]
    for j in js:                                  # even index
        c=np.arange(0,j//2+1);r=A[c,1,0,j];m=2*A[c,3,0,j];r[-1]=0;m[-1]=0
        r=r[::-1];M=m[::-1];Nn=1-M/np.where(r>0,r,1);dM=np.diff(M);w=1/(Nn*np.where(r>0,r,1));w[0]=0
        lg=np.r_[0,np.cumsum(dM*(w[1:]+w[:-1])/2)];G=np.exp(lg);B=np.r_[0,np.cumsum(dM*(G[1:]+G[:-1])/2)];q=B/(Nn**2*np.where(r>0,r,1)**2*G);q[0]=0
        o.append(np.sum(np.diff(r)*(q[1:]+q[:-1])/2))
    return np.array(o)
if __name__=='__main__':
    R=3.;N=801;v,vp=ref.lin(R,N);rng=np.random.default_rng(1)
    for nm,f0 in red.FAM.items():
        f=f0(v);s0=two.thr(v[::2],f[::2])
        for x in (.3,.9,.99,.999):
            h=x*s0*f;js=np.arange(80,N,40);o=red.run(v,h,h,red.E0,False)[1][js];a=A_ray(v,vp,h,js);g=grav(v,h,h)[js];F=np.cos(np.outer(v,np.arange(1,9)))@rng.normal(size=8);of=red.run(v,h,F,red.E0,False)[1][js];gf=grav(v,h,F)[js]
            print('%-6s %.3f I/A min %.3f max %.3g | full/grav f=h min %.3f max %.3f | random f min %.3f max %.3f'%(nm,x,(o/a).min(),(o/a).max(),(o/g).min(),(o/g).max(),(of/gf).min(),(of/gf).max()),flush=True)
