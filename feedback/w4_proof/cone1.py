# one-cone functionals: a=0, integrate over b
import numpy as np
from dens import forms,grid
from parts import minim,val
from gform import gx,gw
def cone(e,terms):
    n=len(e)-1;b=np.concatenate([e[i]+gx*(e[i+1]-e[i]) for i in range(n)]+[e[-1]/gx]);w=np.concatenate([gw*(e[i+1]-e[i]) for i in range(n)]+[e[-1]*gw/gx**2])
    F=forms(0*b,b,e);return {k:sum((F[x].reshape(len(b),-1)*(w*cf(b))[:,None]).T@F[y].reshape(len(b),-1) for cf,x,y in L) for k,L in terms.items()}
one=lambda d:1+0*d
C={'PS0':[(lambda d:1/d**2,'P','S')],'PS1':[(lambda d:2/d**2,'P','S1')],'PJB':[(lambda d:-2/d**3,'P','JB')],'EbEb':[(one,'Eb','Eb')],'G':[(lambda d:-one(d),'Eb','G'),(one,'Eb','M'),(one,'G','M'),(lambda d:-.5*one(d),'G','G')]}
if __name__=='__main__':
    for n,r in ((20,1.7),(24,2.5)):
        e=grid(n,r);X=cone(e,C);l=np.diff(e);k=(e[1:]**2-e[:-1]**2)/2
        for ks in (l,):
            c,g=minim(X['PS1']+X['PJB'],l);print(n,r,'R1 min over E^2: %.4f'%c,np.round(g*np.sqrt(l),2).tolist())
        for mu in (0,.25,.5,.75,1): 
            c,g=minim(X['PS0']+(1-mu)*X['EbEb']+X['G'],np.sqrt(l*k)*0+l*e[1:]**.5);print(' mu',mu,'R0 min over (int s^.5 g^2)^2: %.4f'%c,np.round(g*np.sqrt(l*e[1:]**.5),2).tolist())
