"""Far rays outside a narrow shell: slopes d log X/d log s for X=K, T=2v-U, L=log sup gb, over rays, floor 1e-5. phi=s*A*exp(-((r-1)/w)^2); s relative to the threshold."""
from red import *
def sl(r,h,s,d=.01,fl=1e-5):
    a=q(r,h*s*(1-d));b=q(r,h*s*(1+d));n=min(a[1],b[1])-3;j=np.arange(len(r)//25,n);L=np.log((1+d)/(1-d));o=[]
    for x,y in ((a[6][j],b[6][j]),(2*r[j]-a[5][j],2*r[j]-b[5][j]),(np.log(a[9][j]),np.log(b[9][j]))):
        with np.errstate(all='ignore'): z=np.where(x>fl,np.log(y/x)/L,9)
        i=np.argmin(z);o+=['%.4f(v=%.2f,X=%.2g)'%(z[i],r[j[i]],x[i])]
    return o
if __name__=='__main__':
    for w in (.2,.1,.05,.025,.0125):
        A=None
        for N in (1500,3000):
            r=grid(10.,N,(1.,),eps=w,frac=.6);h=G(r,1.,w)
            if A is None:
                A=.01
                while q(r,A*h)[0]!=1:A*=1.05
                A=bis(lambda x:q(r,x*h)[0],A/1.05,A,1e-6)[0]
            for s in (.2,.5,.9): print('w',w,'N',N,'A* %.5f s/s* %.1f'%(A,s),'K,T,L:',*sl(r,A*h,s),flush=True)
