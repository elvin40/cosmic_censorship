"""minimum over data of 2c1c3/c2^2 as a function of the dimension, phi_v of degree deg-1, labels (y,1). exact values, local search; also S3'(x/S3)"""
from qmin import *;a=sys.argv
from multiprocessing import Pool
def job(t):
    D,y=t;D=fmpq(*map(int,D.split('/')));y=fmpq(*map(int,y.split('/')));b=(9e99,)
    f=lambda z:(lambda q:float(2*q[0]*q[2]/q[1]**2) if q[1]!=0 else 1e9)(val(z,D,y)[0])
    rng=np.random.default_rng(1)
    for k in range(int(a[4])):
        r=minimize(f,rng.normal(size=deg),method='Nelder-Mead',options=dict(maxfev=300))
        if r.fun<b[0]: b=(float(r.fun),r.x)
    q,co=val(b[1],D,y);return 'D %s y %s min 2c1c3/c2^2 = %.4f, c2/c1^2 there %.3f, c3>0 %s, phi_v %s'%(*t,b[0],float(q[1]/q[0]**2),q[2]>0,[round(float(z),3) for z in co])
if __name__=='__main__':
    with Pool(2) as P:
        for r in P.imap(job,[(D,y) for D in a[2].split(',') for y in a[3].split(',')]): print(r,flush=True)
