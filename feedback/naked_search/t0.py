"""comparison with ../refcode/ref.py; run from the repository root"""
import sys,time;sys.path.insert(0,'feedback/refcode');sys.path.insert(0,'feedback/naked_search')
import numpy as np,ref,dn
f=lambda v,p=.45:p*(v/.5)**2*np.exp(-((v-.8)/.25)**2)
g=ref.clus(8.,801,2.15,.01)
for p in(.4,.49,.52,.8):
    A,E,C,T,last,n=ref.go(*g,f(g[0],p),trap=True);r=dn.go(lambda v:f(v,p),g);m=min(len(C),len(r[0]));k=min(last,r[6])//2
    print(p,last,T[:3],r[2:8],np.nanmax(abs(C[:k,0]-r[0][:k,0])),np.nanmax(abs(C[:k,9]/C[:k,0])**2*2/r[0][:k,1]-1))
t=time.time()
for i in range(20): dn.go(lambda v:f(v,.4),g)
print('time/run',(time.time()-t)/20)
for N in(601,801,1601):
    for p in (.3,.48,.4936,.4938,.5,.7,2.):
        t=time.time();print(N,p,dn.depth(lambda v:f(v,p),N=N),round(time.time()-t,2))
