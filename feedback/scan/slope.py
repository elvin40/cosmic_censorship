import csv,glob,numpy as np
for f in sorted(glob.glob('dbl_*.csv')):
    T=np.array([[float(y) for y in l[:5]] for l in csv.reader(open(f))]);T=T[np.argsort(T[:,0])];x,s,b,q=T[:,0],T[:,1],T[:,2],T[:,4];d=np.diff(q)
    print(f,len(T),'max dq* %.2e'%d.max(),'max dlnb*/dlns %.3f'%(np.diff(np.log(b))/np.diff(np.log(s))).max(),'| exponent of |dq*| per x-interval at x=1,2,3,4,4.8:',[round(-10*float(np.log10(d[i+1]/d[i])),3) for i in (7,17,27,37,45) if i+1<len(d)],'max lnb slope at x=%.1f'%x[np.argmax(np.diff(np.log(b))/np.diff(np.log(s)))])
for f in glob.glob('sweep_*.csv'):
    X=np.array((1.,1.5,2.,2.5,3.,3.5,4.,4.5));m=[]
    for l in csv.reader(open(f)): q=np.array([float(y) for y in l[8:]]);sl=1+np.diff(np.log(q))/np.diff(np.log(1-10**-X));m.append((sl.max(),np.diff(q).max(),l[1:5]))
    print(f,len(m),'largest dlnb*/dlns',max(m),'count q* increase',sum(a[1]>0 for a in m))
