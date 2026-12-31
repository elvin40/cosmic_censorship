# where does the blueshift rate decrease with amplitude, and how large is the decrease against the running total of increases?
import sys,numpy as np
sys.path.insert(0,'review_scan');sys.argv=['x']
exec(open("quick_rate.py").read().split("N=601")[0].replace("cache=True","cache=False"))
for N in (401,801):
    v=grid(3.,N);dv=np.gradient(v)
    fam=[v*np.exp(-((v-1.2)/.35)**2),np.exp(-((v-1.0)/.3)**2)-.7*np.exp(-((v-2.0)/.25)**2),np.sin(6*v)*np.exp(-((v-1.5)/.6)**2)]
    for k,h0 in enumerate(fam):
        lo,hi=0.,50.
        for _ in range(40):
            m=(lo+hi)/2
            if runrate(v,m*h0)[0]==0: lo=m
            else: hi=m
        for a,b in ((.6,.8),(.9,.95),(.98,.995)):
            A=runrate(v,a*lo*h0)[1];B=runrate(v,b*lo*h0)[1];d=(B-A)*dv[:,None]   # d[i,j]: change of rate on cone i, ray j, times dy
            neg=np.minimum(d,0);pos=np.maximum(d,0)
            cn=np.cumsum(-neg,axis=0);cp=np.cumsum(pos,axis=0)   # running totals along each ray j over cones i<j
            m=cp>1e-12*cp.max()
            rho=(cn[m]/cp[m]).max()
            ii,jj=np.where(neg<-1e-6*np.abs(d).max())
            w=-neg[ii,jj]
            print('N',N,'fam',k,'s/s* %.3f->%.3f'%(a,b),'max running(neg)/running(pos) %.4f'%rho,'| total neg/pos %.2e'%(-neg.sum()/pos.sum()),
              '| neg located: mean cone y/v_ray %.2f'%(np.average(v[ii]/v[jj],weights=w) if len(w) else np.nan),'mean ray v %.2f'%(np.average(v[jj],weights=w) if len(w) else np.nan),flush=True)
