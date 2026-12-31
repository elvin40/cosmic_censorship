"""Leading mode v(t,.) of the linearized (half-)period map at fixed label of C, by power iteration on one vector (no matrix is stored; memory < 1 GB). Checkpoint after each pass; resumes.
usage: lead.py s5B d21B ...    output data/<name>.npz with hs,d (sup-normalized),g (growth),A,Dx,x,ts,H,mu (multiplier of the last pass)"""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','3'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','3'); sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D]
import numpy as np
GRID=dict(s2B=(400,34,14,.02),s3B=(500,36,14,.01),s4B=(700,40,14,.008),s4C=(700,40,14,.008),s5A=(800,44,12,.005),s5B=(1000,52,14,.003),**{k:(400,34,14,.04) for k in ('d21B','d31B','d41B','d51B','d61B')},d32B=(500,34,14,.03),**{k:(300,24,12,.05) for k in ('d21A','d31A','d41A','d51A','d61A')},d32A=(500,24,12,.03),s2A=(300,24,12,.025),s3A=(380,28,12,.015),t6c=(1200,60,14,.0015))
def comp(nm,tol=1e-9,mx=8):
    f=D+'/data/%s.npz'%nm; p=D+'/data/%s.part.npz'%nm
    if os.path.exists(f): return dict(np.load(f))
    from state import St; n,ne,k,eps=GRID[nm]; c=St(nm,n=n,ne=ne,k=k,eps=eps); s=c.s; x=s.x; j0,v=0,None
    if os.path.exists(p): z=np.load(p); j0,v=int(z['j']),z['v']
    if v is None: v=s.hs[0]*np.linspace(1,.5,len(x)); v=v-v[0]
    v=v/abs(v).max(); Ms=n*len(x)**2*8<2.2e9; W=[]
    for j in range(j0,mx):
        d=[v]; g=[1.]
        for i in range(n):
            if Ms and len(W)==n: M=W[i]
            else:
                M=c.step(i)
                if Ms: W.append(M)
            y=M@d[-1]; y=y-y[0]; q=abs(y).max(); d.append(y/q); g.append(g[-1]*q)
        s1=np.sign(d[-1]@v); er=abs(s1*d[-1]-v).max(); mu=s1*g[-1]; v=s1*d[-1]; print(nm,'pass',j,'rate %.6f sign %+d change %.1e'%(np.log(abs(mu))/c.H,s1,er),flush=True)
        np.savez(p,j=j+1,v=v)
        if er<tol: break
    r=dict(H=c.H,ts=s.ts,x=x,hs=s.hs,d=np.array(d),g=np.array(g),mu=mu,sg0=c.sg0,A=s.o.A,Dx=s.o.D); np.savez(f+'.tmp.npz',**r); os.replace(f+'.tmp.npz',f); os.remove(p); return r
if __name__=='__main__':
    for nm in sys.argv[1:]: comp(nm)
