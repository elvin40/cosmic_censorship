"""dimension control. (a) datum with 2c1c3<c2^2 in D=8 at y=1/10, followed in D, exact; (b) random data: share of data with R3 (or S3, c2) decreasing in y somewhere, per D"""
import sys;sys.argv=[sys.argv[0],'4','']
from qmin import *;import random
f=lambda D,y:(lambda z:(lambda q:float(2*q[0]*q[2]/q[1]**2) if q[1]!=0 else 1e9)(val(z,D,y)[0]))
def opt(D,y,z0,k=400):
    r=minimize(f(D,y),z0,method='Nelder-Mead',options=dict(maxfev=k));return float(r.fun),r.x/np.linalg.norm(r.x)
rng=np.random.default_rng(0);b=min((opt(8,fmpq(1,10),rng.normal(size=4),250) for _ in range(4)),key=lambda t:t[0])
co=[int(round(q*1000)) for q in b[1]@cheb];print('D=8 y=1/10 found',b[0],'phi_v integers',co)
for D in (4,5,6,7,'15/2',8,9,10,12,16,20):
    D=fmpq(*map(int,str(D).split('/')));c=dcoeffs(p0([fmpq(z) for z in co]),3,D);o=[]
    for y in (fmpq(1,20),fmpq(1,10),fmpq(1,5),fmpq(2,5)):
        q=[E(z,y,1) for z in c];o.append('y=%s: %.4f c2/c1^2 %.3g signs(c1,c2,c3) %s'%(y,float(2*q[0]*q[2]/q[1]**2),float(q[1]/q[0]**2),[(z>0)-(z<0) for z in q]))
    print('  D',D,' | '.join(o),flush=True)
z=b[1]
for D in (fmpq(8),fmpq(7),fmpq(6),fmpq(11,2),fmpq(5),fmpq(9,2),fmpq(4)):      # continuation of the minimizer in D
    m,z=opt(D,fmpq(1,10),z,250);print('  continued minimizer D',D,'min 2c1c3/c2^2 = %.4f'%m,flush=True)
