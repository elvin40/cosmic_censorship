"""Quantitative convexity in sigma=s^2 at arrival: R = K''/(K')^2 (weak field 2K4/K2^2; convexity of K: R>=0; convexity of 1-e^{-K}, i.e. concavity of dU/dv: R>=1). Only entries above rounding error. Also refinement of the two resolved failures: K at fixed (u,v) on line dbl2, and D_in on line rand3."""
from sigma import *
def job2(a):
    k,N=a;v=grid(k,N);h=data(k,v);s0=EL.thr(v,h,1e-10);sg=np.unique(np.r_[np.linspace(0,.98,42)[1:],1-10**-np.arange(1.75,4.01,.15)]);K=np.array([dn.run(v,h*s0*x**.5)[2] for x in sg]);j=np.arange(N//25,len(v)-1);Y=K[:,j]
    d=np.diff(Y,axis=0)/np.diff(sg)[:,None];c=2*np.diff(d,axis=0)/(sg[2:]-sg[:-2])[:,None];h1=np.minimum(sg[2:]-sg[1:-1],sg[1:-1]-sg[:-2])[:,None];R=c/((d[1:]+d[:-1])/2)**2;err=4*(1e-16+3e-15*Y[1:-1])/h1**2/((d[1:]+d[:-1])/2)**2;o=[]
    for fl in (1e-3,.3,1.):
        z=np.where((Y[1:-1]>fl)&(err<.02),R,99.);i=np.unravel_index(np.argmin(z),z.shape);o.append('K>%g: R %.4f at sigma/s*^2 %.4f V %.3f K %.3g'%(fl,z[i],sg[i[0]+1],v[j[i[1]]],Y[i[0]+1,i[1]]))
    return '%s N %d | '%(k,N)+' | '.join(o)
if __name__=='__main__':
    for N in (300,600,1200):
        k='dbl2_-0.001';v=grid(k,N);h=data(k,v);s0=EL.thr(v,h,1e-10);s2=np.linspace(0,.97,21)[1:];z=(N//25+43*0) ;jj=np.arange(N//25,N+1,N//60);V=v[jj[51]];q=int(round(V/v[1]));o=[]
        for x in s2[17:20]:
            A=pair.evo(v,h*s0*x**.5)[0][4];e=np.exp(-np.diag(A));U=np.r_[0,np.cumsum((e[1:]+e[:-1])/2*np.diff(v)*2)];o.append((U,A[:,q].copy()))
        L=[]
        for u in np.linspace(3.,2*V,400):
            t=[np.interp(u,U[:q+1],B[:q+1]) if u<=U[q] else np.nan for U,B in o];L.append((t[2]-2*t[1]+t[0],u,*t))
        m=min((l for l in L if l[0]==l[0]),key=lambda l:l[0]);print('fixed (u,v), line',k,'N',N,'V %.3f sigma/s*^2 %.4f %.4f %.4f'%(V,*s2[17:20]),'second difference %.5f at u=%.4f, K = %.5f %.5f %.5f'%m,flush=True)
    for N in (600,1200,2400):
        k='rand3';v=grid(k,N);h=data(k,v);h=h*EL.thr(v,h,1e-10);dr=np.diff(v);cum=lambda F:np.r_[0,np.cumsum((F[1:]+F[:-1])/2*dr)];th=h-np.r_[h[0],cum(h)[1:]/v[1:]];L=cum(np.r_[0,th[1:]**2/v[1:]]);X=(.3,.4,.5);T=np.array([dn.run(v,h*x**.5)[2]-np.r_[0,np.log(cum(np.exp(x*L))[1:]/v[1:])-x*L[1:]] for x in X]);z=T[2]-2*T[1]+T[0];i=int(np.nanargmin(z));print('D_in, line',k,'N',N,'second difference %.6f at V %.3f, D_in = %.5f %.5f %.5f'%(z[i],v[i],*T[:,i]),flush=True)
    with get_context('fork').Pool(4) as P:
        for r in P.imap(job2,[(k,N) for N in (750,1500) for k in lines()]): print(r,flush=True)
