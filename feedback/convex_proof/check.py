"""Checks of the identities and theorems of CONVEX_PROOF.md. Dots = derivatives in t (h=h0+t d) at fixed (tau,w), tau = V - r(ray V).
B: formula (4.5) for r phi'' ; C: decomposition D^2K = Main + Square + Err, and Err/(q^2 D); A: last-ray theorem, ratio -> e^{2K}; D: Vaidya concavity."""
from gauge import *
def back(A,v): # backward second-order y-derivative on a uniform grid
    d=v[1]-v[0];o=np.full_like(A,np.nan);o[2:]=(3*A[2:]-4*A[1:-1]+A[:-2])/2/d;return o
def taugauge(v,h,d):
    O=fields(v,h,d);N=len(v);K,H,r,L,k=[Jt(*O[i]) for i in range(5)];D=lambda A:back(A,v)
    Kc=Jt(*[np.diag(x)[:,None]*np.ones((1,N)) for x in K.a]);lam=J1(ex,K.s(-1));I=[np.zeros((N,N)) for _ in range(3)];hl=(H*lam).a;dv=np.diff(v)
    for i in range(N):
        for z in range(3): I[z][i,i+1:]=np.cumsum((hl[z][i,i+1:]+hl[z][i,i:-1])/2*dv[i:])
    with np.errstate(all='ignore'):
        ph=Jt(*I)*J1(inv,r)
        for i in range(N):
            for z in range(3): ph.a[z][i,i]=H.a[z][i,i]
        G=J1(ex,L)*J1(ex,Kc.s(-1));kr=k*r;mu=kr*J1(inv,G);M=mu*r
        ra=[x[:,-1:] for x in r.a];ry=D(ra[0]);y1=-ra[1]/ry;y2=-(2*ra[2]+2*D(ra[1])*y1+D(ry)*y1**2)/ry
        def tr(F): Fy=D(F[0]);return F[0],F[1]+Fy*y1,2*F[2]+2*D(F[1])*y1+D(Fy)*y1**2+Fy*y2        # value, dot, ddot
        return {n:tr(q.a) for n,q in dict(K=K,h=H,r=r,ph=ph,M=M,mu=mu).items()},np.exp(-K.a[0]),-ry[:,0],2*K.a[2][-1,-1],K.a[0]
tz=lambda q,z:float(np.sum((q[1:]+q[:-1])/2*np.diff(z)))
def cumt(q,z): return np.r_[0,np.cumsum((q[1:]+q[:-1])/2*np.diff(z))]
def N2(v,d): return np.nan
def K2(v,d): c=run(v,0*d,d)[2][-1];return c
def decomp(v,h,d):
    F,lam,ryV,D2K,K0=taugauge(v,h,d);N=len(v);m=np.zeros(N);s=np.zeros(N)
    for i in range(4,N-3):
        j=slice(i,N);r=F['r'][0][i,j];l=lam[i,j];th=F['h'][0][i,j]-F['ph'][0][i,j];et=F['h'][1][i,j]-F['ph'][1][i,j];R=r[-1];M=F['M'][0][i,-1];q=np.r_[0,th[1:]**2*l[1:]/r[1:]];La=cumt(q,v[j]);La=La[-1]-La;mu=np.r_[0,F['mu'][0][i,i+1:]]
        m[i]=2/(R-M)**2*tz(et**2*(1-mu)*l*np.exp(-La),v[j]);s[i]=2*F['M'][1][i,-1]**2/(R-M)**3
    return D2K,tz(m*ryV,v)if 0 else float(np.nansum(m[4:N-3]*ryV[4:N-3])*(v[1]-v[0])),float(np.nansum(s[4:N-3]*ryV[4:N-3])*(v[1]-v[0])),F,lam
if __name__=='__main__':
    print('B: r*phi_ddot, left and right side of (4.5)')
    for N in (201,401,801):
        v=np.linspace(0,1.,N);h=1.6*np.sin(3*v)+.3*v;d=np.cos(5*v)+v*v;_,_,_,F,lam=decomp(v,h,d);o=[]
        for a,b in ((.4,.7),(.6,.95),(.25,1.)):
            i=round(a*(N-1));e=round(b*(N-1));j=slice(i,e+1);J=slice(i,N);w=v[j];l=lam[i,j];h0,al,be=[x[i,j] for x in F['h']];ka,ch=F['K'][1][i],F['K'][2][i];q=(ch-ka**2)*lam[i];r0,r1,r2=[x[i,e] for x in F['r']];rc1=tz((ka*lam[i])[J],v[J]);rw1=tz((ka*lam[i])[e:],v[e:]);rw2=tz(q[e:],v[e:]);p0,p1,p2=[x[i,e] for x in F['ph']]
            hw=(-3*h0[0]+4*h0[1]-h0[2])/2/(v[1]-v[0]);R=tz((be-2*ka[j]*(al-al[0])-(h0-h0[0])*(ch[j]-ka[j]**2))*l,w)+2*rw1*(al[0]-p1)-rc1**2*hw/l[0]+(h0[0]-p0)*rw2;o.append('%.5f %.5f'%(r0*p2,R))
        print(N,' | '.join(o),flush=True)
    print('C: D2K, Main, Square, Err=D2K-Main-Square, Err/(q^2 D), Main/(2 K2(d))  [q=max|h\'|, D=int w (d-c)^2, V=1]')
    for N in (301,601):
        v=np.linspace(0,1.,N)
        for a in (.25,.5,1.,2.,4.):
            for nm,d in (('cos5',np.cos(5*v)),('cos25',np.cos(25*v)),('early',np.exp(-((v-.08)/.03)**2)),('late',np.exp(-((v-.95)/.03)**2))):
                h=a*np.sin(3*v)/3;D2,m,s,_,_=decomp(v,h,d);w=v;c=tz(d[(v>=.5)&(v<=.75)],v[(v>=.5)&(v<=.75)])*4;D=tz(w*(d-c)**2,v);print(N,a,nm,'%.5f %.5f %.5f %.2e  %.4f  %.4f'%(D2,m,s,D2-m-s,(D2-m-s)/(a*a*D),m/2/K2(v,d)),flush=True)
    print('A: last-ray theorem: D2K/(2K2) for d supported in [V-e,V]; target e^{2K(V)}')
    for k,x in (('control',.9),('rand3',.99)):
        R,f=EL.L()[k];V=R*.6 if k=='control' else R*.7
        for N in (1201,2401):
            for e in (.2,.05,.0125,.003):
                g=dn.grid(V,N,V,e/3,.8);h=f(g+1e-300);v0=np.linspace(0,R,1601);h=h*EL.thr(v0,f(v0+1e-300),1e-9)*x;u=np.clip((g-V+e)/e,0,None);o=[]
                for dd in (u*u,u*u*(1-u)**2,u*u*np.cos(12*u)): c=run(g,h,dd);o.append(c[2][-1]/K2(g,dd))
                print(k,'V %.2f N %d e %g: target %.4f ratios'%(V,N,e,np.exp(2*c[0][-1])),' '.join('%.4f'%z for z in o),flush=True)
    print('D: ingoing null dust: r_v=(1-M/r)/2, M=int |a|^2/2; second differences of r and r_v on random segments (RK4)')
    g=np.random.default_rng(1)
    for n in (500,1000,2000):
        g=np.random.default_rng(1);x=np.linspace(0,1,2*n+1);wr=wl=-9.;used=0
        def sol(a):
            M=np.r_[0,np.cumsum((a[1:]**2+a[:-1]**2)/4/(2*n))];r=rs=.05;o=[r];l=[.5*(1-M[0]/r)]
            f=lambda r,i:.5*(1-M[i]/r)
            for i in range(0,2*n,2):
                hh=1/n;k1=f(r,i);k2=f(r+hh/2*k1,i+1);k3=f(r+hh/2*k2,i+1);k4=f(r+hh*k3,i+2);r=r+hh*(k1+2*k2+2*k3+k4)/6
                if r<=M[i+2]: return None
                o.append(r);l.append(f(r,i+2))
            return np.array(o),np.array(l)
        for _ in range(400):
            A=[sum(g.normal()*np.sin((k+1)*np.pi*x) for k in range(6))*x*g.uniform(.1,.9) for _ in range(2)];S=[sol(A[0]),sol(A[1]),sol((A[0]+A[1])/2)]
            if S[0] is None or S[1] is None: continue
            assert S[2] is not None;used+=1;wr=max(wr,((S[0][0]+S[1][0])/2-S[2][0]).max());wl=max(wl,((S[0][1]+S[1][1])/2-S[2][1]).max())
        print(n,'segments',used,'largest (average - midpoint): r %.1e, r_v %.1e (concave: <=0)'%(wr,wl),flush=True)
