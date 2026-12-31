"""Behavior near the threshold: log G and max_v K against x=-log10(1-s/s*), single pulses; local slopes d log G/d ln(1/eps) (positive = monotone)."""
from red import *
if __name__=='__main__':
    for w,R in ((.35,3.),(.6,3.5)):
        for N in (2000,4000):
            r=grid(R,N);f=lambda p:q(r,gauss(r,p,w))
            a=bis(lambda p:f(p)[0],.15,.35,1e-5)[0];c=float(r[f(a*1.0002)[1]]);r=grid(R,N,(c,),eps=1e-5,frac=.5)
            a,b=bis(lambda p:f(p)[0],a*.99,a*1.01,1e-13);X=np.arange(.5,6.01,.1);Z=[f(a*(1-10**-x)) for x in X]
            LG=np.log([z[2] for z in Z]);KM=np.array([np.nanmax(z[6][:z[1]]) for z in Z]);e=np.log(10)*np.diff(X)
            print('w',w,'N',N,'p* %.12f ray %.5f codes'%(a,c),{z[0] for z in Z});print('  logG ',np.round(LG[::5],4).tolist());print('  Kmax ',np.round(KM[::5],3).tolist())
            print('  slope logG',np.round(np.diff(LG)/e,3).tolist(),'\n  slope Kmax min/mean %.3f %.3f'%((np.diff(KM)/e).min(),(np.diff(KM)/e)[20:].mean()),'| slope logG min/mean %.4f %.4f'%((np.diff(LG)/e).min(),(np.diff(LG)/e)[20:].mean()),flush=True)
