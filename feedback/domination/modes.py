"""Background, leading mode v(t,.) of the linearized (half-)period map, and candidate scalar functionals along one (half-)period.
m = d log(1+a) in direction v at fixed label of C. F1 = maximum of log(1+a) over (0,1): value at theta^2=a, so dF1(v)=m at the maximum point.
Usage: modes.py s2A s3A ...   (s1:48x64 = stored background of solution 1). Skip if data file exists."""
import os,sys; sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D]
import numpy as np
def comp(nm):
    f=D+'/data/%s.npz'%nm.replace(':','_')
    if os.path.exists(f): return dict(np.load(f))
    if nm.startswith('s1:'):
        nt,nx=map(int,nm[3:].split('x')); u=np.load(D+'/../r1_cert/sol_s1_%d_%d.npz'%(nt,nx))['u']; H=.5/u[-1]; hb=u[:-1].reshape(nt,nx); C=np.polynomial.chebyshev
        x=(1-np.cos(np.pi*np.arange(nx)/(nx-1)))/2; V=lambda y:C.chebvander(2*y-1,nx-1); Vi=np.linalg.inv(V(x)); Dx=2*np.array([C.chebval(2*x-1,C.chebder(np.eye(nx)[j])) if j else 0*x for j in range(nx)]).T@Vi
        q,w=np.polynomial.legendre.leggauss(nx); q=(1+q)/2; w=w/2; A=np.array([w@(V(y*q)@Vi) for y in x]); xi=np.r_[0,1/x[1:]]
        def F(h): th=h-A@h; J=x*(A@(th*th*xi)); E=np.exp(J-J[-1]); G=E/(A@E)[-1]; B=A@G; return (B-x)*(Dx@h)+(G-B)*th*xi
        c=np.fft.fft(np.r_[hb,-hb],axis=0)/(2*nt); k=np.fft.fftfreq(2*nt,1/(2*nt)); c[abs(k)==nt]=0; bg=lambda t:np.real(np.exp(1j*np.pi/H*k*t)@c); n=64; sub=int(np.ceil(H/n*nx*nx*.35)); dt=H/n/sub; ep=1e-30
        jac=lambda t:np.array([np.imag(F(bg(t)+1j*ep*e))/ep for e in np.eye(nx)]).T
        W=[]
        for i in range(n):
            M=np.eye(nx); J0=jac(i*H/n)
            for j in range(sub): t=(i*sub+j)*dt; Jh=jac(t+dt/2); J1=jac(t+dt); k1=J0@M; k2=Jh@(M+dt/2*k1); k3=Jh@(M+dt/2*k2); k4=J1@(M+dt*k3); M=M+dt/6*(k1+2*k2+2*k3+k4); J0=J1
            W.append(M)
        hs=np.array([bg(i*H/n) for i in range(n+1)]); sg0=-1.; ts=np.linspace(0,H,n+1)
    else:
        from state import get
        c=get(nm); s=c.s; n=c.n; H=c.H; W=[c.step(i) for i in range(n)]; hs,ts,x,A,Dx,sg0=s.hs,s.ts,s.x,s.o.A,s.o.D,c.sg0
    S=np.eye(len(x))
    for M in W: S=M@S
    w,R=np.linalg.eig(S); o=np.argsort(-abs(w)); w=w[o]; v=R[:,o[0]].real; v/=abs(v-v[0]).max(); d=[v]; g=[1.]
    for M in W: y=M@d[-1]; q=abs(y-y[0]).max(); d.append(y/q); g.append(g[-1]*q)
    r=dict(H=H,ts=ts,x=x,hs=hs,d=np.array(d),g=np.array(g),w=w[:8],sg0=sg0,A=A,Dx=Dx); np.savez(f+'.tmp.npz',**r); os.replace(f+'.tmp.npz',f); return r
def fields(r):
    h,d,A,x=r['hs'],r['d'],r['A'],r['x']; xi=np.r_[0,1/x[1:]]; th=h-h@A.T; J=((th*th*xi)@A.T)*x; g=np.exp(J); gb=g@A.T; a=g/gb-1
    tau=d-d@A.T; Q=((2*th*tau*xi)@A.T)*x; m=Q-((g*Q)@A.T)/gb; ze=None; return th,a,m
if __name__=='__main__':
    for nm in sys.argv[1:]:
        r=comp(nm); th,a,m=fields(r); x,ts,H=r['x'],r['ts'],r['H']; n=len(ts)-1; w=r['w']
        k=1+a[:,1:].argmax(1); j=np.arange(n+1); inter=(k<len(x)-1); m1=m[j,k]; s=np.sign(m1[0]); m=m*s; m1=m1*s
        # continuity of the sign frame: d(H) must be sign(w)*d(0); background h(H)=sg0*h(0)
        pos=(m[:,1:]>0).all(0); xs=x[1:][pos]; lo=xs.min() if len(xs) else np.nan
        tv=abs(np.diff(r['hs'],axis=1)).sum(1); s2=np.trapezoid(np.where(x>0,th**2/np.where(x>0,x,1),0),x,axis=1); aC=a[:,-1]; mx=a.max(1)
        print('%-7s nx %d n %d H %.4f rates %s sign(w1) %+d sign(h) %+d | max of a inside (0,1) at all t: %s, x_max in [%.3f,%.3f], a_max in [%.3f,%.3f]'%(nm,len(x),n,H,np.round(np.log(abs(w[:4]))/H,3),np.sign(w[0].real),r['sg0'],inter.all(),x[k].min(),x[k].max(),mx.min(),mx.max()))
        print('        dF1(v)/|v|: min %.4f max %.4f | m at C: min %.4f max %.4f | m>0 at all t for x in %s'%(m1.min(),m1.max(),m[:,-1].min(),m[:,-1].max(),'[%.3f,1] (%d of %d nodes)'%(lo,pos.sum(),len(x)-1) if len(xs) else 'no x'))
        osc=lambda y:'%.3f..%.3f'%(y.min(),y.max())
        print('        over one period: a_C %s | TV(h) on [0,1] %s | int theta^2 dx/x %s | smallest step growth of v %.4f'%(osc(aC),osc(tv),osc(s2),(r['g'][1:]/r['g'][:-1]).min()),flush=True)
