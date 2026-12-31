"""Growing rates (per t, fixed u*, shift = 1) of the period map for: transport only (tau=0) ... full linearization (tau=1), L_tau = [(B-x)d_x + beta] + tau*(nonlocal part); and the independent test field. Pure transport predicts kappa-j(1-kappa).
args: n nx,.. sub"""
import sys; from lin import *
n=int(sys.argv[1]); sub=int(sys.argv[3])
for nx in map(int,sys.argv[2].split(',')):
    o=dss.X(nx)
    if n==0: H0,kap,a=ss13(nx); H=1.; nt=4; h_at=lambda t:H0+kap*t; m=256
    else:
        h,H,a=field(n,nx); nt=len(h); full=np.r_[h,-h]; nn=len(full); c=np.fft.fft(full,axis=0)/nn; kk=np.fft.fftfreq(nn,1/nn); h_at=lambda t:np.real(np.exp(1j*np.pi/H*t*kk)@c); m=nt*sub*4
    dt=H/m; s3=np.sqrt(3)/6; taus=[0,.25,.5,.75,1,'test']; M=[np.eye(nx) for _ in taus]
    for i in range(m):
        Z=[]
        for z in (-s3,s3):
            A,T,be,g1,*_=ops(o,h_at((i+.5+z)*dt)); L=A[:nx,:nx]; W=T+np.diag(be); Z.append([W+t*(L-W) if t!='test' else T+np.diag(be*o.x)@o.B1 for t in taus])
        for j in range(len(taus)): A0,A1=Z[0][j],Z[1][j]; M[j]=expm(dt/2*(A0+A1)+np.sqrt(3)/12*dt*dt*(A1@A0-A0@A1))@M[j]
    print('solution',n,'nx',nx,'<a> %.5f e %.3f; transport prediction'%(a,a/(1-a)),np.round([a-j*(1-a) for j in range(6)],3),flush=True)
    for t,m_ in zip(taus,M):
        w=np.linalg.eigvals(m_); w=w[np.argsort(-abs(w))][:9]; print('  tau',t,[(round(float(np.log(abs(z))/H),3),round(float(np.angle(z)/np.pi),2)) for z in w],flush=True)
