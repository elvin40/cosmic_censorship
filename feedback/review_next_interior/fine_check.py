"""NUMERICAL. Evaluate the stored field escape_z.npy on random points off the author's grid. Run from this folder: ../rigor/.venv/bin/python fine_check.py"""
import sys,os; sys.dont_write_bytecode=True
os.chdir('../next_interior'); sys.path.insert(0,'.')
from escape import *
z=np.load('escape_z.npy'); r=np.random.default_rng(1); worst=9; ml=9; n=0
for lo,hi,tag in ((0,1,'all xi'),(0,.01,'near center'),(.99,1-1e-9,'near cone')):
    w=np.tan(r.uniform(0,1,60)*np.pi/2*.9995+.0003); x=np.sort(r.uniform(lo+2e-4,hi-(2e-4 if hi==1 else 0),70)); P,Q=build(1.,101,x,np.r_[w,1e-5,1e5],4,4); l=P@z; q=-(Q@z)/l; print(tag,len(l),'min l %.4f min rate %.4f'%(l.min(),q.min()),'share below 0.789: %.1e'%(q<.789).mean())
# local minimization of the rate from the worst random points
def ratepts(ts,xs,w):
    P,Q=build(1.,ts,xs,w,4,4); l=P@z; return (-(Q@z)/l),l
xs=np.linspace(.02,1-1e-9,197); w=np.tan(np.linspace(.0003,.9998,121)*np.pi/2); q,l=ratepts(144,xs,w)
i=q.argmin(); iw,it,ix=np.unravel_index(i,(len(w),144,len(xs))); print('dense grid',q.size,'min l %.4f min rate %.4f at tau %.3f xi %.4f w %.4g; share below 0.789 %.1e'%(l.min(),q[i],2*np.pi*it/144,xs[ix],w[iw],(q<.789).mean()))
xs2=np.clip(np.linspace(xs[ix]-.01,xs[ix]+.01,41),1e-3,1-1e-9); w2=np.exp(np.linspace(np.log(w[iw])-.3,np.log(w[iw])+.3,41)); q,l=ratepts(720,xs2,w2); g=q.min(); print('refined min rate %.4f, min l %.4f; k=3: p>=%.3f, lambda<=%.3f; rate needed for lambda<0: %.4f'%(g,l.min(),2.5*g,1-.613855275*2.5*g,1/.613855275/2.5))
