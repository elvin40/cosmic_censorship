"""time-step and ray convergence of ev4.py: evolve one fixed smooth slice of the state for 1.2 units of T (no tuning needed), compare the rate and field for N rays"""
import os,sys; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__))+'/w'); sys.path.insert(0,'.')
from stage import *
z=np.load('../field_3000.npz'); x=z['x']; I=x<=1.0001; i=np.argmin(abs(z['T3']-float(sys.argv[1]))); f=CubicSpline(x[I],z['Y3'][i][I]); dL=float(sys.argv[2]); res={}
xg=np.linspace(.02,1,200)
for N in (375,750,1500,3000,6000,12000):
    r=np.arange(1,N+1)/N; o=run(r,f(r),NS,.9,True); H=o[3]; 
    # take the state when r of the last ray reaches exp(-dL)
    us=H[:,0]; lo,hi=0,len(H)-1
    def st(k): S=run(r,f(r),np.array([us[k]-1e-15]),.9,False)[4][0]; m=np.isfinite(S[0]); return S[0][m],S[1][m]
    while hi-lo>1:
        m=(lo+hi)//2; q=st(m)[0]
        if len(q)>12 and q[-1]>np.exp(-dL): lo=m
        else: hi=m
    L=[];Y=[];U=[]
    for k in range(hi-3,hi+3): R,y=st(k); L.append(-np.log(R[-1]));Y.append(CubicSpline(R/R[-1],y)(xg));U.append(us[k])
    w=[np.prod([(dL-L[b])/(L[a]-L[b]) for b in range(6) if b!=a]) for a in range(6)]; res[N]=(sum(a*b for a,b in zip(w,U)),sum(a*y for a,y in zip(w,Y)))
K=sorted(res)
for a,b in zip(K,K[1:]): print(a,b,'du %.3e'%(res[a][0]-res[b][0]),'rms dh %.3e'%np.sqrt(np.mean((res[a][1]-res[b][1])**2)))
