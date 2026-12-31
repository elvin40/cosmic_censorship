from lib import *
import itertools
R=np.linspace(0,1,41)[:,None]; ph=np.linspace(0,np.pi,37)[None]
def nm(o): s=np.abs(o[:,4])+o[:,5]+1e-300; return (o[:,0]/s).min(),(o[:,1]/(o[:,3]*s*s)).min()
def cm(ch,e,q,mid,y,z,n=0): return min(nm(fG(ch,e,q,mid,y,n,z,np.minimum(R,.9999) if not mid else R,ph)))
if __name__=='__main__':
    for ch,e in [(1,0),(1,.3),(1,.6),(1,1),(1,2),(1,3),(2,.33),(2,.1),(2,0)]:
        E,d=(e,1) if ch==1 else (1,e); cs=1/4 if False else None
        for kap in (0,.15,.25,.35,.5):
            best=max(((cm(ch,e,kap,1,[1,h4*(E+d/4)],[h2*(E+d/4),0,0]),h4,h2) for h4 in (-1,-.5,-.25,0,.25,.5,1) for h2 in (-2,-1,-.5,-.25,0,.25,.5)))
            r,o=pathG(ch,[e,e,kap,kap],E+d/4); fixed=cm(ch,e,kap,1,[1,0],[-.5*(E+d/4),0,0]); print(ch,e,kap,'cap best',np.round(best,3),'h4=0,h2=-.5:',round(fixed,3),'path ok',r,o.round(3))
