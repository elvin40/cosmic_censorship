"""Coordinate mode (shift of the label V) in the label frame: at fixed r its response is q=d log(1+a_C)=c e^{b(t)}(theta^2-zeta^2), b=int(1-a_C). Test against the computed eigenvector of rate 1-kappa.
Also: response of gamma=int a_C dt at fixed (r,V): e^b Q=int_{-inf}^t e^b(1+a)(theta^2-zeta^2), and is Q of one sign?"""
from modes import *
for nm,res in (('s1','a'),('s1','b'),('s2','a'),('s2','b'),('s3','a'),('s3','b'),('s51','a'),('s51','b')):
    s,H,sg,c0,hf=background(nm,res); m={'s1':200,'s2':400,'s3':400,'s51':800}[nm]; ts=np.arange(m+1)/m*H; dt=H/m; r3=np.sqrt(3)/6; M=np.eye(s.nx); E=[]
    for i in range(m): L=s.rhs(hf(ts[i]+np.array([.5-r3,.5+r3])*dt),True)[1]; E.append(expm(dt/2*(L[0]+L[1])+np.sqrt(3)/12*dt*dt*(L[1]@L[0]-L[0]@L[1]))); M=E[-1]@M
    hs=hf(ts); a,th,ph=cone(s,hs); ze=-mis(ts,ph,k=7).derivative()(ts); kap=np.trapezoid(a,ts)/H; tr=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])/2*dt)]; b=tr(1-a); f=th**2-ze**2
    w,V=np.linalg.eig(sg*M); k=np.argmin(abs(np.log(abs(w))/H-(1-kap))+10*(abs(w.imag)>1e-6*abs(w))); d=np.real(V[:,k]); q=[]
    for i in range(m+1):
        G=s.fields((hs[i]+1j*1e-30*d)[None])[1][0]@s.eC; q.append(G.imag/1e-30/G.real); d=E[i]@d if i<m else d
    q=np.array(q); p=np.exp(b)*f; c=(q@p)/(p@p); src=np.exp(b)*(1+a)*f; I=tr(src); Q=(I+I[-1]/(np.exp(b[-1])-1))/np.exp(b)
    print(nm,res,'1-kappa %.5f eigenvalue rate %.5f | misfit of q against c e^b(theta^2-zeta^2): %.1e | theta^2-zeta^2 in [%.3f, %.3f] | sign changes per basic time %d | Q in [%.3f, %.3f]'%(1-kap,np.log(abs(w[k]))/H,abs(q-c*p).max()/abs(q).max(),f.min(),f.max(),(f[1:]*f[:-1]<0).sum(),Q.min(),Q.max()),flush=True)
