"""Standard cap: H=H_D+r0 H2, C x.grad H2=xi|x|^2-2u, so X=r0^2+xi r0|x|^2. Grid margins for null and mid slices."""
from lib import *; from midell import *; from hom import setup
from capscan import nm
def H2of(C,A,xi):
    M=np.array([[2*C[0,0],C[1,0],0],[2*C[0,1],C[0,0]+C[1,1],2*C[1,0]],[0,C[0,1],2*C[1,1]]]); return np.linalg.solve(M,np.array([xi,0,xi])-2*np.array([A[0,0],2*A[0,1],A[1,1]]))
def zof(e,k,mid,xi):
    c,A0,_=setup(e,k); A=Aex(e,c,k*k) if mid else A0; C=A+J@np.diag([e+c,e-c]); h=H2of(C,A,xi); Q=Qell(C); w=np.hypot(e,(C[0,0]+C[1,1])/2); W=np.array([Q[0,0],2*Q[0,1],Q[1,1]])/w
    # h=h2 W+ i0 (xx-yy)+ i1 2xy
    h2=(h[0]+h[2])/(W[0]+W[2]); q=h-h2*W; return np.r_[h2,q[0],q[1]/2]
if __name__=='__main__':
    R=np.r_[np.linspace(0,1,81),1-np.geomspace(1e-6,.01,10)][:,None]; ph=np.linspace(0,np.pi,49)[None]
    for e in (0,.2,.4,.5,.7,1,2,4,10,40):
        km=np.sqrt(max(0,(1-4*e*e)/2)); 
        for mid in (0,1):
            o=[]
            for f in ((0,.05,.2,.5,.8,.95) if not mid else (.75,.9,1)):
                k=km+f*(1-km); q=np.sqrt(1-k*k) if mid else k
                for x0 in (0.,.25,.5): 
                    xi=x0*(1 if mid else 1+k); m=nm(fG(1,e,q,mid,[1,0],0,zof(e,k,mid,xi),R if mid else np.minimum(R,1-1e-6),ph)); o.append(round(min(m),2))
            print(e,'mid' if mid else 'null',np.array(o).reshape(-1,3).tolist())
