"""Test of the code by an Einstein equation it never uses: the u-theta component, evaluated on the numerical solution."""
from derive import *
from evolve import run,np
b,v,U,J,p=map(F,['b','v','U','J','p']); Att=Y2+L*Y/2; h=s.zeros(4)
h[0,0]=-(v/r+2*b*V/r)*G*Y; h[0,1]=h[1,0]=-2*b*G*Y; h[0,2]=h[2,0]=-r**2*U*Yt; h[2,2]=r**2*J*Att; h[3,3]=-r**2*S**2*J*Att
E=s.expand(s.simplify(dRic(h,p*Y)(0,2)/Yt)); print('u-theta residual expression:',E)
K=.1; l=2; ds_=None
for ds in (.04,.02,.01):
  st=[run(K,l,ds,2+i*ds,keep=3,prof=True)[2] for i in (-1,0,1)]; q=st[1]; n=min(len(z['x']) for z in st); x=q['x'][:n]; DD=q['D'][:n]
  dx=lambda f:np.gradient(f,ds,edge_order=2)/DD
  th=x*q['w'][:n]; val={}
  def put(sym,f,ft,ftt=None,deg=0):   # q=(-u)^deg Q(T,x), at u=-1
    qu=ft+x*dx(f)-deg*f; val.update({sym:f,D(sym,r):dx(f),D(sym,r,r):dx(dx(f)),D(sym,u):qu,D(sym,u,r):dx(qu)})
  for j in (0,1):
    val={}
    for sym,nm,dg in ((b,'b',0),(v,'v',1),(U,'U',-1),(J,'J',0),(p,'p',0)):
        f=[z[nm][:n,j] for z in st]; put(sym,f[1],(f[2]-f[0])/(2*ds),deg=dg)
    g_=q['g'][:n]; put(be,np.log(g_)/2,0*x); put(V,x*q['gb'][:n],0*x,deg=1)
    val[D(ph,r)]=q['w'][:n]; val[D(ph,u)]=q['k']+th
    ds_=sorted(E.atoms(s.Derivative)|{b,v,U,J,p,be,V},key=lambda z:-s.count_ops(z)-10*isinstance(z,s.Derivative))
    sy=[s.Dummy() for _ in ds_]; ee=E.xreplace(dict(zip(ds_,sy))).subs({r:s.Symbol('X'),L:l*(l+1)}); assert not ee.atoms(s.Function)-{q_ for q_ in ee.atoms(s.exp)},ee
    terms=[s.lambdify([s.Symbol('X')]+sy,t_,'numpy')(x,*[val[z] for z in ds_]) for t_ in ee.args]; m=(x>.2*q['xc'])&(x<.9*q['xc'])
    print(f'h={ds} data={"pJ"[j]} max|residual|/max|largest term| on .2<x/xc<.9: {abs(sum(terms))[m].max()/max(abs(t_*np.ones(n))[m].max() for t_ in terms):.2e}',flush=True)
