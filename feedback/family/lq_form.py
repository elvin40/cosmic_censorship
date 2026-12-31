import sys; sys.path.insert(0,'<repo>/feedback/family')
import numpy as np
# LQ form Q[y]=int |y'+eps J y|^2+|y|^2/4+c y^T(eps s3 - s1)y : minimal Fourier symbol, and explicit truncated packet
J=np.array([[0,-1.],[1,0]]); s3=np.diag([1.,-1]); s1=np.array([[0,1.],[1,0]])
for e,c in [(2,.5),(2,.89),(2,.9),(2,1),(5,.98),(5,1),(5,3),(1,.7),(1,.72),(.3,.32),(.3,.33),(0,.24),(0,.26)]:
    M=c*(e*s3-s1); w=np.linspace(-e-3,e+3,200001)
    H=lambda w:(w*w+e*e+.25)*np.eye(2)+2*w*e*(1j*J)*(1)+M
    a=w*w+e*e+.25; low=a-np.sqrt(4*e*e*w*w+c*c*(1+e*e)); i=low.argmin()
    cs=(e if e>=.5 else e*e+.25)/np.sqrt(1+e*e); out=''
    if low[i]<0:
        W=w[i]; lam,V=np.linalg.eigh(H(W)); 
        for T in (20,50,100,200,400,1000):
            s=np.linspace(0,T,int(T*200)+1); best=9
            for sg in (1,-1):
                y=np.real(V[:,0][:,None]*np.exp(1j*sg*W*s))*np.sin(np.pi*s/T); yd=np.gradient(y,s,axis=1,edge_order=2); q=yd+e*J@y; best=min(best,np.trapezoid((q*q).sum(0)+.25*(y*y).sum(0)+np.einsum('it,ij,jt->t',y,M,y),s)/np.trapezoid((y*y).sum(0),s))
            if best<0: out=f'packet of log-length {T}: Q/|y|^2={best:.4f}'; break
    print(f'eps {e} c {c} c* {cs:.5f} min symbol {low[i]:.4f} at omega {abs(w[i]):.3f}',out)
