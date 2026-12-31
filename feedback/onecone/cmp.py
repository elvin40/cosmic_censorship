import numpy as np,jax.numpy as jnp,sys
sys.path.insert(0,'../allorder')
from simple import direct
from core import summary
def gam(hf,t,Hc):  # Hc(v)=int_v^1 h
    v=t/(1+t);return (hf(v)-Hc(v)*(1+t))/(1+t)
from scipy.special import erf
if __name__=='__main__':
    for w,a in((.03,2),(.1,20),(.001,1000),(.01,100),(.2,4)):
        hf=lambda x:a*np.exp(-(x/w)**2);hx=lambda x:-2*x/w**2*hf(x);Hc=lambda v:a*w*np.sqrt(np.pi)/2*(erf(1/w)-erf(v/w))
        t=np.geomspace(1e-7,1e6,20000);s={k:float(x) for k,x in summary(jnp.array(t),jnp.array(gam(hf,t,Hc))).items()};r=direct(hf,hx,6001)
        print(w,a,'core I/(QG) %.6g G %.6g A %.6g E %.4g | direct %.6g G %.6g A %.6g'%(s['Is']/s['Qs']/s['G'],s['G'],s['A'],s['E'],r['ratio'],r['G'],r['A']))
