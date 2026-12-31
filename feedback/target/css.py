"""Self-similar solutions F=e^{i om tau} f(z), z=-r/t, tau=log(-t), of 3+1 gravity with Ric = 2 Re(dF dF*)/(1-ka|F|^2)^2 (Hirschmann-Eardley gr-qc/9511052).
Target metric |dF|^2/(1-ka|F|^2)^2 has curvature -4 ka. ka=1: 5+1 vacuum on T^2. Chebyshev collocation on 0<=z<=z2 (z2 = past cone), pseudo-arclength in ka, rates from the full linearization, exterior by ODE in w (dw=b dz/z^2)."""
import os; os.environ['OMP_NUM_THREADS']='4'
import numpy as np,sys,json; from numpy.polynomial import chebyshev as C; from scipy.integrate import solve_ivp; from scipy.linalg import eig
def grid(N):
    c=-np.cos(np.pi*np.arange(N)/(N-1)); V=C.chebvander(c,N-1); dV=np.array([C.chebval(c,C.chebder(e)) if j else 0*c for j,e in enumerate(np.eye(N))]).T; return (c+1)/2,2*dV@np.linalg.inv(V)
def res(d,z,ka,om):
    """d = tuple of nodal functions (real parts carried separately so that complex step works)"""
    fr,fi,pr,pi,u,b,frz,fiz,prz,piz,uz,bz,frzz,fizz,prt,pit,bt=d
    rho=1-ka*(fr*fr+fi*fi); De=b*b-z*z; qr,qi=pr-om*fi,pi+om*fr          # q = F_tau (rotated)
    c1=z*z*(u-2)+(u+2)*b*b-z*z*bt/b; c2=z*(bt/b+1-u)
    Sr=De*(frz*frz-fiz*fiz)+2*z*(frz*qr-fiz*qi)-(qr*qr-qi*qi); Si=2*De*frz*fiz+2*z*(frz*qi+fiz*qr)-2*qr*qi; k=2*ka*z/rho
    ttr,tti=prt-2*om*pi-om*om*fr,pit+2*om*pr-om*om*fi
    wr=z*(De*frzz-ttr)+2*z*z*(prz-om*fiz)+frz*c1+qr*c2+k*(fr*Sr+fi*Si); wi=z*(De*fizz-tti)+2*z*z*(piz+om*frz)+fiz*c1+qi*c2+k*(fr*Si-fi*Sr)
    Kr,Ki=z*frz-qr,z*fiz-qi
    return wr,wi,z*uz-z*z*(u+1)/rho**2*(frz**2+fiz**2+(Kr**2+Ki**2)/b**2)+u*(u+1),z*bz-u*b
def lin(base,z,ka,om,i):
    h=1e-30; d=[np.asarray(x,complex) for x in base]; d[i]=d[i]+1j*h; return [np.imag(r)/h for r in res(d,z,ka,om)]
def unpack(v,N): return v[:N],v[N:2*N],v[2*N:3*N],v[3*N:4*N],v[4*N],v[4*N+1]
def base(v,D):
    N=len(D); fr,fi,u,b,z2,om=unpack(v,N); Z=D/z2; o=0*fr; return (fr,fi,o,o,u,b,Z@fr,Z@fi,o,o,Z@u,Z@b,Z@(Z@fr),Z@(Z@fi),o,o,o)
def system(v,x,D,ka):
    N=len(x); z2,om=v[4*N:]; z=z2*x; B=base(v,D); Z=D/z2; r=res(B,z,ka,om); R=np.r_[np.concatenate(r),v[N],v[4*N-1]-z2]; J=np.zeros((4*N+2,4*N+2)); I=np.eye(N)
    for i,(col,op) in {0:(0,I),1:(1,I),4:(2,I),5:(3,I),6:(0,Z),7:(1,Z),10:(2,Z),11:(3,Z),12:(0,Z@Z),13:(1,Z@Z)}.items():
        for e,c in enumerate(lin(B,z,ka,om,i)): J[e*N:e*N+N,col*N:col*N+N]+=np.broadcast_to(c,(N,))[:,None]*op
    h=1e-30; J[:4*N,4*N+1]=np.concatenate(res(B,z,ka,om+1j*h)).imag/h
    w=v.astype(complex); w[4*N]+=1j*h; J[:4*N,4*N]=np.concatenate(res(base(w,D),w[4*N]*x,ka,om)).imag/h
    Jk=np.r_[np.concatenate(res(B,z,ka+1j*h,om)).imag/h,0,0]
    J[4*N,N]=1; J[4*N+1,4*N-1]=1; J[4*N+1,4*N]=-1
    R[3*N]=v[3*N]-1; J[3*N]=0; J[3*N,3*N]=1; Jk[3*N]=0
    return R,J,Jk
def newton(v,x,D,ka,tol=1e-10):
    for _ in range(25):
        R,J,_j=system(v,x,D,ka); d=np.linalg.solve(J,-R); v=v+d*min(1,1/abs(d).max())
        if abs(d).max()<tol: return v
    if abs(d).max()<1e-6: return v      # round-off floor of the second derivatives
    raise RuntimeError('newton %g'%abs(d).max())
def rates(v,x,D,ka):
    N=len(x); z2,om=v[4*N:]; z=z2*x; B=base(v,D); Z=D/z2; I=np.eye(N); A=np.zeros((6*N,6*N)); M=np.zeros((6*N,6*N))
    r0=[np.broadcast_to(c,(N,)) for c in ()]
    for i,(col,op) in {0:(0,I),1:(1,I),2:(2,I),3:(3,I),4:(4,I),5:(5,I),6:(0,Z),7:(1,Z),8:(2,Z),9:(3,Z),10:(4,Z),11:(5,Z),12:(0,Z@Z),13:(1,Z@Z)}.items():
        for e,c in enumerate(lin(B,z,ka,om,i)): e2=(2,3,4,5)[e]; A[e2*N:e2*N+N,col*N:col*N+N]+=np.broadcast_to(c,(N,))[:,None]*op
    for i,col in {14:2,15:3,16:5}.items():
        for e,c in enumerate(lin(B,z,ka,om,i)): e2=(2,3,4,5)[e]; M[e2*N:e2*N+N,col*N:col*N+N]-=np.broadcast_to(c,(N,))[:,None]*I
    for k in (0,1): A[k*N:k*N+N,(k+2)*N:(k+2)*N+N]=I; M[k*N:k*N+N,k*N:k*N+N]=I
    A[5*N]=0; M[5*N]=0; A[5*N,5*N]=1
    w=-eig(A,M,right=False); w=w[np.isfinite(w)]; return w[np.argsort(-w.real)]
def common(w1,w2,lo=-1.,big=60,tol=2e-3):
    w1=w1[(abs(w1)<big)&(w1.real>lo)]; w2=w2[abs(w2)<2*big]; return [w for w in w1 if abs(w2-w).min()<tol*(1+abs(w))]
def exterior(v,x,D,ka):
    N=len(x); fr,fi,u,b,z2,om=unpack(v,N); g0=(fr[-1]+1j*fi[-1])*np.exp(-1j*om*np.log(z2)); fz=((D@fr)[-1]+1j*(D@fi)[-1]); G0=np.exp(-1j*om*np.log(z2))*(fz-1j*om*(fr[-1]+1j*fi[-1]))   # Dg/v, v=1
    def f(w,y):
        g,G,v=y[0]+1j*y[1],y[2]+1j*y[3],y[4]; rho=1-ka*abs(g)**2; U=((1-v*v)*abs(G)**2+om*om*abs(g)**2)/rho**2
        Gw=-(2*v*G*(U+1j*om)+g*(1j*om*(U+1)-om*om)+2*ka/rho*g.conjugate()*((v*G+1j*om*g)**2-G*G))/(v*v-1); return [G.real,G.imag,Gw.real,Gw.imag,U-1],U
    # Taylor step off v=1: G_w at v=1 by l'Hopital from the collocation polynomial
    e=1e-4; xx=1+e/ (z2/1.)*z2/z2; 
    ev=lambda P,s:C.chebval(2*s-1,np.linalg.solve(C.chebvander(2*x-1,N-1),P)); s=1+2e-4; zz=z2*s; f1=ev(fr,s)+1j*ev(fi,s); f1z=(ev(D@fr,s)+1j*ev(D@fi,s))/z2; b1=ev(b,s); ph=np.exp(-1j*om*np.log(zz)); v0=b1/zz; g=ph*f1; G=ph*(zz*f1z-1j*om*f1)/v0
    e1=lambda w,y:y[4]+1-1e-5; e2=lambda w,y:f(w,y)[1]-1e4; e1.terminal=e2.terminal=True; m=[]
    q=solve_ivp(lambda w,y:f(w,y)[0],[0,60],[g.real,g.imag,G.real,G.imag,v0],rtol=1e-11,atol=1e-13,method='DOP853',events=[e1,e2]); us=[f(0,y)[1] for y in q.y.T]
    k='naked' if len(q.t_events[0]) else 'trapped' if len(q.t_events[1]) else '?'; y=q.y[:,-1]; gg=abs(y[0]+1j*y[1]); R=1-ka*gg**2
    return dict(ext=k,max2m=max(x/(1+x) for x in us),uH=om**2*gg**2/R**2,gH=gg,dw=q.t[-1])
def start(N):
    x,D=grid(N); om,z2,f0=1.176952722,2.609093475,.892555411872; ka=1.
    def rh(z,y):
        fr,fi,u,b,a,c=y; r=res((fr,fi,0.,0.,u,b,a,c,0.,0.,0.,0.,0.,0.,0.,0.,0.),z,ka,om); De=b*b-z*z; return [a,c,-r[2]/z,-r[3]/z,-r[0]/(z*De),-r[1]/(z*De)]
    rho=1-f0**2; e=1e-3; u2=om*om*f0*f0/(3*rho**2); F2=-(1j*om*f0+om*om*f0+2/rho*f0**3*om*om)/3
    q=solve_ivp(rh,[e,z2-5e-3],[f0+F2.real*e*e/2,F2.imag*e*e/2,u2*e*e,1+u2*e*e/2,F2.real*e,F2.imag*e],rtol=1e-12,atol=1e-14,dense_output=True)
    s=np.linspace(e,z2-5e-3,300); Y=q.sol(s); P=[C.Chebyshev.fit(s,Y[k],24,domain=[0,z2])(z2*x) for k in range(4)]; return x,D,newton(np.r_[np.concatenate(P),z2,om],x,D,ka)
def interp(v,x,x2): N=len(x); V=np.linalg.inv(C.chebvander(2*x-1,N-1)); T=C.chebvander(2*x2-1,N-1)@V; return np.r_[np.concatenate([T@v[k*N:k*N+N] for k in range(4)]),v[4*N:]]
def report(v,x,D,ka,full=True):
    N=len(x); fr,fi,u,b,z2,om=unpack(v,N); Z=D/z2; z=z2*x; f=fr+1j*fi; fz=Z@f; rho=1-ka*abs(f)**2; W=1j*om*f-z*fz; alg=((abs(W)**2/b**2+abs(fz)**2)*z*z+2*z*(fz*W.conj()).real)/rho**2
    o=dict(ka=ka,curv=-4*ka,f0=fr[0],om=om,z2=z2,uC=u[-1],mC=u[-1]/(1+u[-1]),con=abs(alg-u).max(),fmax=abs(f).max(),tail=max(abs(np.linalg.solve(C.chebvander(2*x-1,N-1),y)[-3:]).max() for y in (fr,fi,u,b)),**exterior(v,x,D,ka))
    if full:
        x2,D2=grid(N+12); v2=newton(interp(v,x,x2),x2,D2,ka); w=common(rates(v,x,D,ka),rates(v2,x2,D2,ka)); o['rates']=[[round(float(a.real),4),round(float(a.imag),4)] for a in w if a.imag>=-1e-9]
        o['N']=sum(1 for a in w if a.real>1e-3 and abs(a-1)>2e-3); o['dom']=abs(v2[-1]-om)
    return {k:(float(a) if isinstance(a,(np.floating,float)) else a) for k,a in o.items()}
if __name__=='__main__':
    N=int(sys.argv[1]); up=float(sys.argv[2]); down=float(sys.argv[3]); out=open('css_%d.jsonl'%N,'a'); x,D,v0=start(N); o=report(v0,x,D,1.); print('control ka=1:',o,flush=True); out.write(json.dumps(o)+'\n')
    for sgn,end in ((-1,down),(1,up)):
        v,ka,t,ds=v0,1.,None,.05; W=np.r_[np.full(4*N,.5/np.sqrt(N)),1,1,1]; k=0; last=ka
        while (ka-end)*sgn<0 and k<900:
            R,J,Jk=system(v,x,D,ka); q=np.r_[np.linalg.solve(J,-Jk),1.]; q/=np.linalg.norm(W*q); q*=(sgn if t is None else np.sign((W*W*t)@q)); t=q; ok=False
            while ds>1e-6:
                p=np.r_[v,ka]+ds*t; u=p.copy()
                try:
                    for i in range(10):
                        R,J,Jk=system(u[:-1],x,D,u[-1]); d=np.linalg.solve(np.block([[J,Jk[:,None]],[(W*W*t)[None]]]),-np.r_[R,(W*W*t)@(u-p)]); u=u+d
                        if not np.isfinite(d).all() or abs(W*d).max()>5*ds and i: break
                        if abs(d).max()<1e-8: ok=True; break
                except np.linalg.LinAlgError: pass
                if ok: break
                ds/=2
            if not ok: print('step fails at',ka); break
            v,ka=u[:-1],float(u[-1]); k+=1; ds=min(ds*(1.5 if i<=4 else 1),.1*max(1,abs(ka)))
            if k%4==0:
                try: o=report(v,x,D,ka)
                except Exception as e: print('report',ka,e); break
                o['tk']=float(t[-1]); out.write(json.dumps(o)+'\n'); out.flush(); print(k,{a:o[a] for a in ('ka','f0','om','z2','mC','ext','max2m','uH','N','rates','con','tail','tk')},flush=True)
