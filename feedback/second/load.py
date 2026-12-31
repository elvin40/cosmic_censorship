"""Load a converged solution: from load import load, sample.   s,u=load('sol/second_K48.npz') ; h,ph,G,B=sample(s,u,x) on (tau_i=i/nt of half a period, x) for 0<=x<=1 (G=g/gb1, B=gb/gb1).
python load.py : residual check on an independent polynomial grid (examples/dss.py) and the mass flux identity, neither used by the solver."""
from refdata import *
from numpy.polynomial import chebyshev as Ch
def load(f,**k):
    z=np.load(f); return Two(int(z['K']),ln=z['ln'],xm=float(z['xm']),**k),z['u']
def ser(c,X): return sum(z*X**i for i,z in enumerate(c))
def sample(s,u,xs,nc=220,sm=.2):
    """march to Chebyshev nodes in the line variable (two pieces: center to sm, C to sm), then map to x at every time"""
    A,N,F,H=s.split(u); A,N,F=A[:,None],N[:,None],F[:,None]; cs=s.center(A,N,H); cc=s.cone(F,H)[:4]; xs=np.asarray(xs); out=np.zeros((4,s.nt,len(xs)))
    nd=np.cos(np.pi*(np.arange(nc)+.5)/nc); P=[]
    for side,(a,b),X0,ser_,sg0 in (('c',(np.log(s.x0),np.log(1-sm)),s.line(1-s.x0)[0],cs,1-s.x0),('C',(np.log(s.y0),np.log(sm)),1-s.line(s.y0)[0],cc,s.y0)):
        zz=(a+b)/2+(b-a)/2*np.sort(nd); Y=np.array([ser(c,X0) for c in ser_]); sh=Y.shape; q=(lambda z:1-np.exp(z)) if side=='c' else np.exp; jc=(lambda z:-np.exp(z)) if side=='c' else np.exp
        f=lambda z,y:(jc(z)*s.f(q(z),y.reshape(sh),H)).ravel(); r=DOP853(f,a,Y.ravel(),b,rtol=s.rtol,atol=s.rtol); L=[]; j=0
        while r.status=='running':
            r.step(); d=r.dense_output()
            while j<nc and zz[j]<=r.t: L.append(d(zz[j]).reshape(sh)[...,0]); j+=1
        C=np.linalg.solve(Ch.chebvander(np.sort(nd),nc-1),np.array(L).reshape(nc,-1)).reshape(nc,4,s.nt); P.append((a,b,q,C))
    for i in range(s.nt):
        lo=np.zeros(len(xs)); hi=np.ones(len(xs)); T=s.Xc[i]
        for _ in range(60): m=(lo+hi)/2; v=Ch.chebval(2*m-1,T)>xs; lo=np.where(v,m,lo); hi=np.where(v,hi,m)
        sg=(lo+hi)/2; yc=float(1-s.line(s.y0)[0][i,0]); xc=float(s.line(1-s.x0)[0][i,0])
        for j,x in enumerate(xs):
            if 1-x<=yc: out[:,i,j]=[ser([z[i,0] for z in c],1-x) for c in cc]
            elif x<=xc: out[:,i,j]=[ser([z[i,0] for z in c],x) for c in cs]
            else:
                a,b,_,C=P[0] if sg[j]>sm else P[1]; z=np.log(1-sg[j]) if sg[j]>sm else np.log(sg[j]); out[:,i,j]=Ch.chebval((2*z-a-b)/(b-a),C[:,:,i])
    return out
def check(s,u,nx=80):
    import dss; from final import residual
    p=dss.Prob(s.nt,nx); h=sample(s,u,p.o.x)[0]; v=np.r_[h.ravel(),.5/u[-1]]; R=p.F(v).reshape(s.nt,nx); con=residual(p,v,p)[1]; return p,v,R,con
if __name__=='__main__':
    for f,Pk in (('sol/thr_two.npz',3.4454524022),('sol/second_K64.npz',7.6963085225)):
        s,u=load(f); r=np.linalg.norm(s.res(u)); e=[]
        for nx in (96,128): p,v,R,con=check(s,u,nx); e.append(np.sqrt(np.mean(R**2))); print(f,'P %.10f matching residual %.1e'%(2*u[-1],r),'nx',nx,'evolution equation rms %.1e'%e[-1],'mass flux rms %.1e'%np.sqrt(np.mean(con**2)),flush=True)
        assert r<1e-8 and abs(2*u[-1]-Pk)<1e-8 and e[1]<e[0]/5
    print('ok')
