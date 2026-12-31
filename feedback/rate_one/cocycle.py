"""Vacuum Jacobi equation J''=-S J/lam^2, tau=-log|lam|, S symmetric trace-free periodic in tau (many frequencies), J=e^{-tau/2}j: j''=(1/4-S)j.
Principal solution = stable plane of the monodromy. Test <n> <= 1/2, n=1-m, m=1/2-(1/2)<tr j'j^-1>/2..., on disconjugate samples; adversarial ascent; fixed axis bound (2-sqrt2)/4."""
import numpy as np; from scipy.linalg import expm
rng=np.random.default_rng(1); J0=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
def Sfun(c,P,t):                                    # c: (2,nf,2) Fourier coefficients of the two components
    f=np.arange(c.shape[1]); w=2*np.pi*f/P; e=np.cos(np.outer(t,w)); s=np.sin(np.outer(t,w)); return (e@c[:,:,0].T+s@c[:,:,1].T)
def run(c,P,N=400,fixed=False):
    t=(np.arange(N)+.5)*P/N; d=P/N; v=Sfun(c,P,t); v=v if not fixed else v*[1,0]
    r=np.empty((N,4,4))
    for i,(a,b) in enumerate(v): A=np.zeros((4,4)); A[:2,2:]=np.eye(2); A[2:,:2]=.25*np.eye(2)-np.array([[a,b],[b,-a]]); r[i]=expm(A*d)
    M=np.eye(4)
    for i in range(N): M=r[i]@M
    w,V=np.linalg.eig(M); o=np.argsort(abs(w)); 
    if abs(w[o[1]])>1-1e-4 or abs(w[o[2]])<1+1e-4: return None
    # orthonormal real basis of the stable plane
    B=V[:,o[:2]]; B=np.linalg.svd(np.c_[B.real,B.imag])[0][:,:2]
    # disconjugacy: solution vanishing at 0 has det j>0 over several periods
    Y=np.r_[np.zeros((2,2)),np.eye(2)]; y=[]; Q=B; 
    for k in range(6):
        for i in range(N):
            Y=r[i]@Y; dt=np.linalg.det(Y[:2]); 
            if dt<=0: return None
            Y=Y/np.sqrt(abs(Y).max()**2)
    lg=.0; sg=[]
    for i in range(N): Q=r[i]@Q; sg.append(np.linalg.det(Q[:2]))
    if min(sg)*max(sg)<=0: return None
    ex=np.log(abs(w[o[:2]])).sum()/P; n=.5+ex/2; q=n-0 ; return n,-np.log(abs(w[o[:2]]))/P
fin=None;best=0;cnt=0;mx=[]
for tr in range(1500):
    P=rng.uniform(1,12); nf=rng.integers(1,7); c=rng.normal(size=(2,nf,2))*rng.uniform(.05,2)*(1+np.arange(nf))[None,:,None]**rng.uniform(-1,1); x=run(c,P,160)
    if x: cnt+=1; mx.append(x[0]); 
    if x and x[0]>best and run(c,P,640): best=x[0]; bc=(c,P)
print('random many-scale vacuum samples: disconjugate, hyperbolic',cnt,' max <n>',best)
for sc in range(1500):
    c,P=bc; c2=c+rng.normal(size=c.shape)*10**rng.uniform(-3,-.3)*(abs(c).max()); x=run(c2,P,160)
    if x and x[0]>best and (y:=run(c2,P,640)): best=x[0]; bc=(c2,P); fin=y
print('after ascent: max <n>',best,' 640 steps',run(*bc,N=640))
# start from a rotating shear with small modulation
best=0
for tr in range(1500):
    w0=rng.uniform(.2,3); P=np.pi/w0; a=rng.uniform(.1,1)*(w0*w0+.25); c=np.zeros((2,4,2)); c[0,1,0]=a; c[1,1,1]=a; c+=rng.normal(size=c.shape)*.1*a*rng.uniform(); x=run(c,P,160)
    if x and x[0]>best and run(c,P,640): best=x[0]; bc=(c,P)
print('perturbed rotating shear: max <n>',best,run(*bc,N=640))
b2=0
for tr in range(1500):
    P=rng.uniform(1,12); nf=rng.integers(1,7); c=rng.normal(size=(2,nf,2))*rng.uniform(.05,.6); x=run(c,P,160,fixed=True)
    if x and x[0]>b2: b2=x[0]; b2c=(c,P)
for sc in range(800):
    c,P=b2c; c2=c+rng.normal(size=c.shape)*10**rng.uniform(-3,-.5)*abs(c).max(); x=run(c2,P,160,fixed=True)
    if x and x[0]>b2: b2=x[0]; b2c=(c2,P)
print('shear axis fixed: max <n>',b2,run(*b2c,N=640,fixed=True),' constant-coefficient bound (2-sqrt2)/4 =',(2-2**.5)/4)
print('rotating constant shear, w=1/2, c=1/2-1e-3: n=%.4f'%(.5-.5*np.sqrt(.5-2*.25+2*np.sqrt(.25-(.5-1e-3)**2))))
# Kasner: exponents m_i of the past cone, vertex -> O, against max(p_i,1+p_k-p_i)/(1+p_k)
print('Kasner axis k: m_i from cones with vertex eps->0 | principal values | n')
def cone(p,k,e):
    l=lambda t:(t**(1+p[k])-e**(1+p[k]))/(1+p[k]); t=np.array([1.,1.001]); o=[]
    for i in range(3):
        if i!=k:
            z=1+p[k]-2*p[i]; I=(t**z-e**z)/z if abs(z)>1e-12 else np.log(t/e); o.append(np.log(t**p[i]*I)@[-1,1]/(np.log(l(t))@[-1,1]))
    return np.array(o)
for u in (1.,1.2,2**.5,2.,3.):
    D=1+u+u*u; p=np.array([-u,1+u,u*(1+u)])/D
    for k in range(3):
        m=cone(p,k,1e-60); pr=[max(p[i],1+p[k]-p[i])/(1+p[k]) for i in range(3) if i!=k]; print('u=%.3f k=%d'%(u,k+1),np.round(m,4),np.round(pr,4),'n=%.4f'%(1-np.mean(pr)))
