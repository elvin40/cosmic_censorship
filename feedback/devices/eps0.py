"""reflection family for small e: test K(V,V)=-(1/2)log(1-s^2/s*^2), and s*^2 -> e/max(X^2), X=r^e p"""
import numpy as np;from fam import *
v0=lambda N:np.linspace(0,1,N)
for e in(.2,.1,.05,.025):
    for N in(101,201):
        v=v0(N)
        for nm,p in(('const',.5+0*v),('rising',2*v/3)):
            s=thr(v,p,e=e);o=[]
            for fr in(.3,.6,.9,.99):
                K,k,ok=sol(v,p,s*fr,e=e);o.append((round(-2*K[-1]/np.log(1-fr**2),4),round(marg(K,k)[-1]*2*np.sqrt(1-fr**2),4)))
            print(e,N,nm,'s*^2 max X^2/e = %.4f'%(s*s*p[-1]**2/e),'  ratio of K to the law, ratio of margin to the law:',o,flush=True)
