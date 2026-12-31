"""Trapped spheres in F(eps,c). Slice r=r0+x^T A x (A between the two null cones A-,A+ of cone_algebra.py), surfaces f=const,
f = cos(al)*(sigma-h) + sin(al)*(x^T Q x)^2, h=-(R^2)/4+h4(x)+r0*h2(x). Outer expansion of k=grad(r-R)+mu grad f, mu>0."""
import numpy as np, sympy as sp
from scipy.optimize import minimize
r,x,y,e,c=sp.symbols('r x y e c')
S=(e+c)*x**2+(e-c)*y**2; D=r**2+S**2; F=r+e*S; W=[1,-sp.diff(S,y),sp.diff(S,x),0]; B=[0,0,-4*((e+c)*x**3/3+(e-c)*x*y**2),1]
gs=sp.Matrix(4,4,lambda i,j:(W[i]*B[j]+W[j]*B[i])/2+F/D*B[i]*B[j]+(D if i==j and i in(1,2) else 0))
er=sp.Matrix([1,0,0,0]); es=sp.Matrix([0,0,0,1]); ex=sp.Matrix([-W[1],1,0,0]); ey=sp.Matrix([-W[2],0,1,-B[2]])
Gs=2*(es*er.T+er*es.T)-4*F/D*er*er.T+(ex*ex.T+ey*ey.T)/D
fl=sp.lambdify((r,x,y,e,c),[list(gs),list(Gs)]+[list(gs.diff(v)) for v in (r,x,y)],'numpy',cse=True)
def geom(P,ep,cc):
    P=np.asarray(P,float); n=len(P); o=fl(P[:,0],P[:,1],P[:,2],ep,cc)
    arr=[np.stack([np.broadcast_to(np.asarray(v,float),(n,)) for v in q],-1).reshape(n,4,4) for q in o]
    g,G=arr[0],arr[1]; dg=np.zeros((n,4,4,4)); dg[...,0],dg[...,1],dg[...,2]=arr[2],arr[3],arr[4]
    low=.5*(dg.transpose(0,1,2,3)+dg.transpose(0,1,3,2)-dg.transpose(0,3,1,2))   # m,b,c
    return g,G,np.einsum('nam,nmbc->nabc',G,low)
def cones(ep,cc):
    cp2=cc**2*(1+ep**2); disc=(1+4*ep**2)**2-16*cp2; m=((1-4*ep**2)+np.sqrt(disc+0j))/2; k=np.sqrt(m+0j)
    if abs(k.imag)>1e-12: return None
    k=k.real; o=[]
    for s in (k,-k):
        z=cc*(ep-1j)/(s-2j*ep); a=(1+s)/2; o.append(np.array([[a+z.real,z.imag-cc],[z.imag-cc,a-z.real]]))
    return k,o[1],o[0]
def poly2(co,X):  # quadratic form value, grad, hess ; co=(xx,xy,yy)
    x,y=X.T; H=np.array([[2*co[0],co[1]],[co[1],2*co[2]]]); g=X@H; return .5*np.sum(g*X,1),g,np.broadcast_to(H,(len(X),2,2))
def poly4(q,X):
    x,y=X.T; a,b,c_,d,e_=q
    v=a*x**4+b*x**3*y+c_*x*x*y*y+d*x*y**3+e_*y**4
    g=np.stack([4*a*x**3+3*b*x*x*y+2*c_*x*y*y+d*y**3,b*x**3+2*c_*x*x*y+3*d*x*y*y+4*e_*y**3],-1)
    h=np.empty((len(X),2,2)); h[:,0,0]=12*a*x*x+6*b*x*y+2*c_*y*y; h[:,1,1]=2*c_*x*x+6*d*x*y+12*e_*y*y; h[:,0,1]=h[:,1,0]=3*b*x*x+4*c_*x*y+3*d*y*y
    return v,g,h
def sq(p): v,g,h=p; return v*v,2*v[:,None]*g,2*(np.einsum('ni,nj->nij',g,g)+v[:,None,None]*h)
def expansions(X,al,r0,A,h4,h2,Q,ep,cc):
    n=len(X); co=lambda M:(M[0,0],2*M[0,1],M[1,1]); R,gR,hR=poly2(co(A),X); R=R+r0
    v4=poly4(h4,X); v2=poly2(h2,X)
    gh=-.5*R[:,None]*gR+v4[1]+r0*v2[1]; hh=-.5*(np.einsum('ni,nj->nij',gR,gR)+R[:,None,None]*hR)+v4[2]+r0*v2[2]
    _,gq,hq=sq(poly2(co(Q),X)); ca,sa=np.cos(al)[:,None],np.sin(al)[:,None]
    a=np.zeros((n,4)); a[:,0]=1; a[:,1:3]=-gR; b=np.zeros((n,4)); b[:,3]=ca[:,0]; b[:,1:3]=-ca*gh+sa*gq
    Ha=np.zeros((n,4,4)); Ha[:,1:3,1:3]=-hR; Hb=np.zeros((n,4,4)); Hb[:,1:3,1:3]=-ca[...,None]*hh+sa[...,None]*hq
    P=np.column_stack([R,X,np.zeros(n)]); g,G,Ga=geom(P,ep,cc)
    Ha=Ha-np.einsum('nabc,na->nbc',Ga,a); Hb=Hb-np.einsum('nabc,na->nbc',Ga,b)
    ua=np.einsum('nij,nj->ni',G,a); ub=np.einsum('nij,nj->ni',G,b); aa=np.sum(ua*a,1); ab=np.sum(ua*b,1); bb=np.sum(ub*b,1); det=aa*bb-ab**2
    Pr=G-(bb[:,None,None]*np.einsum('ni,nj->nij',ua,ua)+aa[:,None,None]*np.einsum('ni,nj->nij',ub,ub)-ab[:,None,None]*(np.einsum('ni,nj->nij',ua,ub)+np.einsum('ni,nj->nij',ub,ua)))/det[:,None,None]
    # future null normals a/sqrt(-aa) +- b'/|b'|, b'=b-(ab/aa)a tangent to the slice (b itself can be null or timelike)
    ta=np.einsum('nij,nij->n',Pr,Ha); tb=np.einsum('nij,nij->n',Pr,Hb); na=np.sqrt(np.abs(aa)); bp=np.sqrt(np.abs(bb-ab**2/aa)); tp=(tb-ab/aa*ta)/bp
    sl=np.where((aa<0)&(det<0),0,1)
    return ta/na+tp, ta/na-tp, abs(ta)/na+abs(tp)+1e-300, sl, ta, aa
def split(p,ep,cc):
    k,Am,Ap=cones(ep,cc); ka=1/(1+np.exp(-p[0])); A=Am+ka*(Ap-Am); L=np.array([[np.exp(p[1]),0],[p[2],np.exp(-p[1])]]); return A,L@L.T,p[3:8],p[8:11]
def grids(nal=25,nph=24,nrho=16):
    al=np.linspace(0,np.pi,nal); ph=np.arange(nph)*np.pi/nph; a,f=np.meshgrid(al,ph,indexing='ij')
    X1=np.stack([np.cos(f),np.sin(f)],-1).reshape(-1,2); al1=a.ravel()
    t=np.linspace(0,.97,nrho); rho=t/(1-t); q,f=np.meshgrid(rho,ph,indexing='ij'); X2=np.stack([q*np.cos(f),q*np.sin(f)],-1).reshape(-1,2)
    return X1,al1,X2
def values(p,ep,cc,g):
    A,Q,h4,h2=split(p,ep,cc); X1,al1,X2=g; out=[]
    for X,al,r0 in ((X1,al1,0.),(X2,np.zeros(len(X2)),1.),(X2,np.full(len(X2),np.pi),1.)):
        t1,t2,nr,sl,ta,aa=expansions(X,al,r0,A,h4,h2,Q,ep,cc); out.append((np.where(sl>0,2+0*t1,t1/np.sqrt(np.abs(aa))/1.),np.where(sl>0,2+0*t1,t2/np.sqrt(np.abs(aa))),(X,r0)))
    # scale invariant: multiply by length ~ D^{1/2}|x|... use sqrt(R)*R as length unit
    res=[]
    for t1,t2,(X,r0) in out:
        R=r0+np.einsum('ni,ij,nj->n',X,A,X); l=(R+np.sum(X*X,1))**1.5; res.append((t1*l,t2*l))
    return res
def cost(p,ep,cc,g,both=False):
    v=values(p,ep,cc,g); m=[np.max(a) for a,b in v]+([np.max(b) for a,b in v] if both else [])
    return max(m)+.0*np.sum(p**2)
def search(ep,cc,p0=None,both=False,seed=0,it=4000):
    g=grids(17,16,12) if p0 is not None else grids(13,12,10); rng=np.random.default_rng(seed); best=None
    for t in range(6):
        q=(np.zeros(11) if p0 is None else p0)+ (0 if t==0 else rng.normal(size=11)*.3)
        for s in range(3): q=minimize(cost,q,args=(ep,cc,g,both),method='Nelder-Mead',options=dict(maxfev=it,adaptive=True,initial_simplex=np.vstack([q,q+.15*np.eye(11)]))).x
        f=cost(q,ep,cc,g,both)
        if best is None or f<best[0]: best=(f,q)
        if best[0]<-.05: break
    return best
if __name__=='__main__':
    import sys
    for ep,cc in [(0,0),(1,0),(2,0),(2,.2),(2,.5)]:
        b=search(ep,cc); print(ep,cc,'k',cones(ep,cc)[0],'coarse',b[0],'fine',cost(b[1],ep,cc,grids(61,60,40)),'p',np.round(b[1],3).tolist(),flush=True)
