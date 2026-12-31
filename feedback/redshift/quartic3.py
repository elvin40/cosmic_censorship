"""Quartic coefficient for a ray x=X far outside data supported in [0,1] (H = d/dr(r phi), phi = polynomial-cosine modes times (1-r^2)^2). Minimize K4/K2^2; negative = K/s^2 not monotone."""
from quartic import *
from multiprocessing import get_context
def B(n,X,m):
    x=np.linspace(0,X,n);e=1e-5;w=lambda x:np.where(x<1,(1-np.minimum(x,1)**2)**2,0.);o=[]
    for k in range(m):
        F=lambda x:x*w(x)*np.cos(np.pi*k*x);o.append((F(x+e)-F(x-e))/(2*e))
    return np.array(o),x[1]
def obj(a,B,d): z=K24(a@B,d);return z[1]/z[0]**2
def go(z):
    m,X,sd=z;g=np.random.default_rng(sd);a=g.normal(size=m);s=minimize(obj,a/np.linalg.norm(a),args=B(int(40*X)+1,X,m),method='BFGS',options=dict(maxiter=60))
    return m,X,sd,round(s.fun,4),[round(obj(s.x,*B(int(f*X)+1,X,m)),4) for f in (80,120)],np.round(s.x/np.abs(s.x).max(),3).tolist()
if __name__=='__main__':
    with get_context('fork').Pool(8) as p:
        for x in p.imap_unordered(go,[(m,X,sd) for X in (1.5,3.,8.) for m in (2,5,9) for sd in range(2)]): print(x,flush=True)
