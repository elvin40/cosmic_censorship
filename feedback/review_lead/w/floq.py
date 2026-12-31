"""multipliers of the linearized half-period map (h -> -h after the map) on the antiperiodic part of the evolved field, polynomials on [0,XL]. args gfile H v-independent"""
import sys; from scipy.linalg import expm
import newF; from newF import *
def fl(p,u,m=240):
    P=1/u[p.n]; T=P/2; f=u[:p.n].reshape(p.nt,p.nx); F=np.r_[f,-f]; n=len(F); c=np.fft.fft(F,axis=0)/n; k=np.fft.fftfreq(n,1/n); M=np.eye(p.nx); dt=T/m; s3=np.sqrt(3)/6
    for i in range(m):
        t=np.array([i+.5-s3,i+.5+s3])*dt; h=np.real(np.exp(2j*np.pi/P*np.outer(t,k))@c); _,L=X.rhs(p.o,h,True); M=expm(dt/2*(L[0]+L[1])+np.sqrt(3)/12*dt*dt*(L[1]@L[0]-L[0]@L[1]))@M
    w=np.linalg.eigvals(-M); w=w[np.argsort(-abs(w))]; return w,np.log(abs(w))/T
if __name__=='__main__':
    H=float(sys.argv[2])
    def J(a): t0,XL,nx,K=a; p=X.PE(64,nx,XL); u=newF.G(p,t0,H,K); w,l=fl(p,u); return a,X.info(p,u),w[:7],l[:7]
    L=[(t0,XL,nx,K) for t0 in (.3,1.2,2.2) for XL,nx,K in ((1.,32,40),(1.,44,40),(1.1,40,40),(1.,44,25))]
    with get_context('fork').Pool(8) as P:
        for a,i,w,l in P.imap(J,L): print(a,'a %.4f mu %.4f'%(i['a'],i['mu']),'mult',np.round(w,3),'rates',np.round(l,3),flush=True)
