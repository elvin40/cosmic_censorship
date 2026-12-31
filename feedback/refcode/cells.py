"""Center cell of the other codes: rate K_y (or (g-gbar)/(2r)) for linear data h=b v, b=1e-3, divided by the exact leading value; full first cone and cones with 2, 3, 4 rays. And 2m/r at the first sphere for strong data."""
import sys;sys.path[:0]=['../review_scan','../scan','../review_four','../ratio','../pairing']
import numpy as np,dn,ev,s4,core
b=1e-3;N=101;v=np.linspace(0,1,N);d=v[1]
def rdn(i):
    k=np.zeros(N);F=np.zeros(N);dn.rhs(v,b*v,0*v,i,N,k,F,np.zeros(3));return k[i+1:]/(b*b*(v[i+1:]-v[i])/12)
def rcore(i):
    W=np.zeros((4,N));core.rhs(v,b*v,b*v,0*v,0*v,i,N,W[0],W[1],W[2],W[3],np.zeros((6,N)));return W[0][i+1:]/(b*b*(v[i+1:]-v[i])/12)
def rs4(i):
    h=(b*v)[None];z=lambda:np.zeros((1,N));k,F=z(),z();s4.rhs(np.full(N,d),h,z(),i,N,1.,False,k,F,*[z() for _ in range(8)]);return k[0,i+1:]/d/(b*b*(v[i+1:]-v[i])/12)
def rev(n):
    r=v[1:n+1];p,g,q=np.zeros((3,n));ev.geom(r,b*r,n,p,g,q);return (g-q)/r/(b*b*r/12)
for nm,f in (('dn',rdn),('ratio/core',rcore),('s4',rs4)): print(nm,'first cone, cells 1-5',np.round(f(0)[:5],4),'| 2 rays',np.round(f(N-2),4),'3 rays',np.round(f(N-3),4),'4 rays',np.round(f(N-4),4))
print('scan/ev (geom; also red, lead/ev4)',np.round(rev(100)[:5],4),'1 ray off center',np.round(rev(1),4),'2',np.round(rev(2),4))
for A in (3.,10.,100.):
    p,g,q=np.zeros((3,1));r=np.array([d]);m=ev.geom(r,np.array([A]),1,p,g,q);r2=v[1:3];p,g,q=np.zeros((3,2));m2=ev.geom(r2,A*np.array([1.,2.]),2,p,g,q);o=np.zeros(3);dn.rhs(np.array([0,d]),np.array([0,A]),np.zeros(2),0,2,np.zeros(2),np.zeros(2),o);print('strong data slope*cell %g: max mu dn (2 rays) %.4f, ev (2 rays off center) first sphere %.4f max %.4f'%(A,o[0],1-q[0]/g[0],m2[0]))
