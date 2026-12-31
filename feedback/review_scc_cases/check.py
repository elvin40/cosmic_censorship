# Checks for REVIEW_SCC_CASES.md
import numpy as np
from scipy.special import j0,y0,j1,y1
rng=np.random.default_rng(0)
# (1) Theorem 4 Step 2 anchors a_j = s_j e0 + r e_j: smallest margin s-gap - spatial distance
for n in (2,3,6,9,10):
    s=np.linspace(.2,.8,n+2)[1:-1]; gap=s[1]-s[0]
    print('n',n,'s-gap %.4f'%gap,'r=.05: spatial %.4f'%(.05*2**.5),'timelike' if gap>.05*2**.5 else 'NOT timelike','| r=1/(8n):','timelike' if gap>2**.5/(8*n) else 'NOT')
# (2) Gram error eps on {0.1e0, a_j, e0}: distance to the nearest Lorentz image, linear or sqrt? ; axis-only control
def lorentz_err(n,eps):
    eta=np.diag([-1.]+[1.]*n); s=np.linspace(.2,.8,n+2)[1:-1]
    A=np.zeros((n+1,n+1)); A[0,0]=1                 # columns = anchors e0,a_1..a_n
    for j in range(n): A[0,j+1]=s[j]; A[j+1,j+1]=1/(8*n)
    E=rng.normal(size=(n+1,n+1)); E=(E+E.T)/2; E/=abs(E).max()
    Ai=np.linalg.inv(A); D=Ai.T@(eps*E)@Ai          # M^T eta M = eta + D
    X=np.linalg.solve(eta,D); w=np.eye(n+1)+X/2-X@X/8+X@X@X/16   # M=(1+X)^{1/2}, Lorentz factor 1
    return np.linalg.norm((w-np.eye(n+1))@A)/eps
for n in (3,10): print('n',n,'anchor error/eps',[round(lorentz_err(n,e),1) for e in (1e-5,1e-6,1e-7)])
print('axis only: rapidity/sqrt(eps)',[round(np.arccosh(1+e)/e**.5,3) for e in (1e-4,1e-6,1e-8)])
# (3) polarized Gowdy modes: a''+n^2 e^{-2tau}a=0 has solutions J0(nt),Y0(nt); inverse of data(t=1)->(v,w) grows polynomially in n
for n in (1,10,100,1000):
    M=np.array([[j0(n),y0(n)],[n*j1(n),n*y1(n)]])   # rows: a, a_tau=-t d/dt at t=1
    print('mode',n,'|M| %.3g |M^-1| %.3g'%(np.linalg.norm(M,2),np.linalg.norm(np.linalg.inv(M),2)))
# (4) Theorem 5 exponents, computed from the metric: volume, height, E-rate
v=np.linspace(-20,20,400001); P=np.maximum(abs(v*v-1)/4,np.maximum(abs(1-v)/2,abs(1+v)/2))
hA=(v*v-1)/4; vol=2+2*hA; height=1+hA+P
print('fixed-angle strip: min(vol+1-height)=%.4f'%(vol+1-height).min()); d=vol-height
print('interval strip: min=%.2e at |v|='%d.min(),np.unique(np.round(abs(v[d<1e-9]),4)))
# (5) Theorem 4 on exact Kasner: comoving-to-tilted observers E~t^{-pmax}; exact height integral vs volume
for p in ([-1/3,2/3,2/3],[1/3]*3,[.05,.05,.9],[1,0,0]):
    p=np.array(p); print('p',np.round(p,3),'height exponent',round(1+abs(p).max(),3),'volume exponent',1+round(p.sum(),3),'excluded' if 1+p.sum()>1+abs(p).max()+1e-12 else 'not excluded')
