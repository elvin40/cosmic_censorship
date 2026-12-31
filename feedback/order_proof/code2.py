"""Second, independent code for two fields: central time u, unknowns r,h1,h2,K on ingoing rays, classical RK4, own center treatment (cubic-free: linear extrapolation in r^1), rays dropped at arrival; g by exact exponential of trapezoid in r. Compares e^{-K}D_h(f)/D_0(f) at arrival of the last ray with two.resp."""
import sys;from two import *
@nb.njit(cache=True,error_model='numpy')
def der(r,H,K,i0,dr,dH,dK):
    N=len(r);m=H.shape[0];L=0.;J=0.;qp=0.;gp=1.;I=np.zeros(m);hc=np.zeros(m);rp=0.
    for a in range(m): hc[a]=H[a,i0]-(H[a,i0+1]-H[a,i0])*r[i0]/(r[i0+1]-r[i0]) if i0+1<N else H[a,i0]
    hp=hc.copy()
    for j in range(i0,N):
        d=r[j]-rp;s=0.
        for a in range(m): I[a]+=d*(H[a,j]+hp[a])/2;t=H[a,j]-I[a]/r[j];s+=t*t
        q=s/r[j];L+=d*(q+qp)/2;g=np.exp(L);J+=d*(g+gp)/2;gb=J/r[j];k=(g-gb)/(2*r[j]);dr[j]=-gb/2;dK[j]=k
        for a in range(m): dH[a,j]=k*(H[a,j]-I[a]/r[j]);hp[a]=H[a,j]
        rp=r[j];qp=q;gp=g
@nb.njit(cache=True,error_model='numpy')
def evo(v,H0,cfl):
    r=v[1:].copy();H=H0[:,1:].copy();N=len(r);K=np.zeros(N);i0=0;m=H.shape[0];D=[(np.zeros(N),np.zeros((m,N)),np.zeros(N)) for _ in range(4)];R=np.zeros(N);G=np.zeros((m,N));Q=np.zeros(N);out=np.zeros(N)
    while i0<N-2:
        du=cfl*(r[i0+1]-r[i0]) if i0+1<N else r[i0]
        for s in range(4):
            c=(0.,.5,.5,1.)[s]
            if s==0: R[:]=r;G[:]=H
            else: R[:]=r+c*du*D[s-1][0];G[:]=H+c*du*D[s-1][1]
            if R[i0]<=0: return out*np.nan
            der(R,G,Q,i0,D[s][0],D[s][1],D[s][2])
        for s in range(4):
            w=du*(1.,2.,2.,1.)[s]/6;r+=w*D[s][0];H+=w*D[s][1];K+=w*D[s][2]
        # drop the ray when it is close to the center; remaining k ~ linear in r
        while i0<N-1 and r[i0]<.6*(r[i0+1]-r[i0]): out[i0]=K[i0]+D[0][2][i0]*r[i0];i0+=1;D[0][0][:i0]=0;D[0][1][:,:i0]=0;D[0][2][:i0]=0;D[1][0][:i0]=0;D[1][1][:,:i0]=0;D[1][2][:i0]=0;D[2][0][:i0]=0;D[2][1][:,:i0]=0;D[2][2][:i0]=0;D[3][0][:i0]=0;D[3][1][:,:i0]=0;D[3][2][:i0]=0
    return out
if __name__=='__main__':
    T=[('one',.9,lambda v:np.cos(2*v)),('two',.99,lambda v:np.exp(-((v-2.2)/.3)**2)),('packet',.95,lambda v:np.sin(3*v)),('core',.99,lambda v:np.cos(np.pi*v)),('ker',.97,lambda v:v**2),('sq',.9,lambda v:np.exp(-(v/.4)**2))]
    for nm,x,f in T:
        for N in (401,801,1601):
            v=np.linspace(0,3,N);h=FAM[nm](v);s=x*thr(v,h)*h;F=f(v)[None];j=int(.8*(N-1))
            c,K,k=resp(v,s,F,False);_,_,k0=resp(v,0*v,F,False);Kd=dn.run(v,s)[2];a=np.exp(-Kd[j])*k[0,0,j]/k0[0,0,j]
            e=.03;A=evo(v,np.array([s,0*s]),.5);B=evo(v,np.array([s,e*f(v)]),.5);B2=evo(v,np.array([s,e/2*f(v)]),.5);z=evo(v,np.array([0*s,e*f(v)]),.5);z2=evo(v,np.array([0*s,e/2*f(v)]),.5)
            R=lambda p,q,o:(4*(q-o)/(e/2)**2-(p-o)/e**2)/3
            b=np.exp(-A[j-1])*R(B,B2,A)[j-1]/R(z,z2,0*z)[j-1];print(nm,x,N,'K %.6f %.6f'%(Kd[j],A[j-1]),'e^-K D_h/D_0: %.6f (dn-type) %.6f (second code)'%(a,b),flush=True)
