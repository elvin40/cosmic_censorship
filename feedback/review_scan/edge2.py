"""edge.py on grids clustered at the outer ray R: K(R;s_R(1-eps)) against the bound -log(1-(s/s_R)^2), and local slope dlogW/dlogs is >=2 iff kappa/(2(e^K-1))>=1."""
import sys;sys.path.insert(0,'../redshift');sys.path.insert(0,'../scan')
from edge import *
if __name__=='__main__':
    pass
    for k,(R,f) in D.items():
        for N in (500,1000,2000):
            v=grid(R,N,R,1e-7,.7);h=f(np.minimum(v+1e-300,R));sR=thr(lambda s:dn.run(v,s*h)[0]==0);o=[]
            for e in (1e-1,1e-2,1e-3,1e-4,1e-5,1e-6):
                s=sR*(1-e);d=min(.01,e/10);a,b,c=[dn.run(v,s*x*h)[2][-1] for x in (1-d,1,1+d)];ka=(c-a)/np.log((1+d)/(1-d));o.append('%.0e: K %.3f bound %.2f E-ratio %.3g'%(e,b,-np.log(1-(1-e)**2),ka/2/np.expm1(b)))
            print(k,N,'s_R %.8f'%sR,' ; '.join(o),flush=True)
