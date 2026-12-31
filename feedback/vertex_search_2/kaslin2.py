from kaslin import *
oms=[.5,1.,1.5,2.,3.,6.,11.]
for n in (14,16,20): r=run(Axi(n),np.array([1/3,1/3,4/3]),np.array([3.4,3.4,1.7]),oms); print('u=1 axisym n',n,['%.4f'%x for x,_ in r],'null part %.0e'%max(y for _,y in r),flush=True)
oms=list(np.round(np.exp(np.linspace(np.log(.2),np.log(20),60)),3))
for n in (10,14): r=np.array([x for x,_ in run(Axi(n),np.array([1/3,1/3,4/3]),np.array([3.4,3.4,1.7]),oms)]); d=np.diff(np.log(r)); print('fine scan n',n,'min %.4f at om %.2f; largest change of log c between neighbours %.3f'%(r.min(),oms[r.argmin()],np.abs(d).max()),flush=True)
