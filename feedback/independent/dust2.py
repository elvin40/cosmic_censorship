"""Dust-limit response at arrival V=1 with the reduced (I,b) system of order2/red.py, against high-frequency waves (mf). Energy normalization int A dv=1, wave: A=theta^2 -> 1/2."""
import sys;sys.path.insert(0,'../order2')
from mf import *
import red
from socp import background
def dust(v,h,cs,wd):
    N=len(v);L=background(v,h[None])[1];o=[]
    for c in cs:
        p=np.maximum(0,1-np.abs(v-c)/wd);p/=np.trapezoid(p,v);e=np.zeros((N,N))
        for i in range(N): e[i,i:]=p[i:]/L[i,i:]**2
        K,I,P,_,_=red.run(v,h,0*v,e,False);o.append(I[-1])
    return np.array(o),K[-1]
if __name__=='__main__':
    cs=(.02,.05,.1,.2,.4,.6,.8,.9)
    for nm,hh in (('lin',lambda v:v),('two',lambda v:red.FAM['two'](2.5*v)),('packet',lambda v:red.FAM['packet'](2.5*v))):
      for N in (161,321,641):
        v=np.linspace(0,1,N);h=hh(v);h=h*.9*thr(v,h[None]);print(nm,N,'dust w=.02',*(np.round(z,3) for z in dust(v,h,cs,.02)),flush=True)
      G=N-1;q=[]
      for c in cs:
        f=np.exp(-((v-c)/.008)**2)*np.sin(250*(v-c)) if c>.03 else np.exp(-((v-c)/.004)**2)*np.sin(300*(v-c));n=np.trapezoid(f*f,v);q.append(resp(v,h[None],f[None],np.array([G]),np.array([G]))[2][0,0]/n)
      print(nm,'wave',np.round(q,3))
