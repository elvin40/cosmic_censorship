"""One c for all phases of the threshold solution? 18 phases of family 1, weights author, x(1-x), x^2(1-x), L=1. Also smallest range over phases of the forced rate, and the author's count at c=1/2."""
from rs import *
CS=np.arange(.4,.9,.01); TS=np.geomspace(20,20000,70); B,S=bgrun(TAGS[0],128,Tend=7.8); R={}
WS={'author':W,'x(1-x)':YQ*(1-YQ),'x^2(1-x)':YQ**2*(1-YQ),'1':1+0*YQ,'x(1-x)^.5':YQ*(1-YQ)**.5}
for T in np.arange(4.0,5.72,.1):
    K=kit(B,S,T,64); h1=-state(B,S,K['T']+HE,64)[1]
    for n,w in WS.items(): R.setdefault(n,[]).append([(r[0],r[3]) for r in cone(*setup(K['o'],K['P'],K['h'],h1,20,w)[:3],CS,TS)])
for n,r in R.items(): r=np.array(r); m=r[:,:,0].min(0); j=m.argmax(); print('%-10s best worst-case margin %+.4f at c=%.2f; phases with a cone %d of 18; forced rate over phases %.2f to %.2f'%(n,m[j],CS[j],(r[:,:,0].max(1)>0).sum(),*(lambda q:(q.min(),q.max()))(np.log(np.maximum(r[:,:,1].max(1),1))/2/HE)))
