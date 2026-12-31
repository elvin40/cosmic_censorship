"""Response I(V,V) to a point source e at (t,rho), divided by its flat value 1/(V-t)^2. Minimum over sources and targets."""
import sys;sys.path[:0]=['../order_proof','../review_scan']
import numpy as np,red,two
def W(v,h,srcs):
    N=len(v);d=v[1]-v[0];out=[]
    for i,j in srcs:
        es=np.zeros((N,N));es[i,j]=1/d/d if i else 2/d/d          # weight: d in y (half at i=0), d in v
        K,I,P,KK,II=red.run(v,h,np.zeros(N),es,False);out.append(I)
    return np.array(out)
if __name__=='__main__':
    for N in (61,121):
        v=np.linspace(0,1,N);st=(N-1)//20;srcs=[(i,j) for i in range(0,N-1,st) for j in sorted({i+st//3 or i+1,i+2*(st//3) or i+2,*range(i+st,N-1,2*st)}) if j<N-1 and j>i]
        for nm,h in (('v',v),('tanh',np.tanh(4*(v-.5))),('sin2',np.sin(6*v)),('sin4',np.sin(12*v)),('v2',v*v),('tent',np.abs(v-.4))):
            sl=np.abs(np.gradient(h,v)).max()
            for q in (.4,.8,1.2,2.,2.6):
                w=W(v,h*q/sl,srcs);fl=np.array([[1/(v[k]-v[i])**2 if k>j else np.nan for k in range(N)] for i,j in srcs]);r=w/fl
                r[:,:]=np.where(np.arange(N)[None]>np.array([j for i,j in srcs])[:,None]+1,r,np.nan)
                if not np.isfinite(w).all(): print(N,nm,q,'not regular');continue
                a=np.unravel_index(np.nanargmin(r),r.shape);print(N,'%-5s q=%.1f min %.3f at t=%.2f rho=%.2f V=%.2f  max %.3f | V=1: min %.3f'%(nm,q,r[a],v[srcs[a[0]][0]],v[srcs[a[0]][1]],v[a[1]],np.nanmax(r),np.nanmin(r[:,-1])),flush=True)
