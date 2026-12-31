"""Fine phase grid (35 phases, step 0.05, one half echo) for a single c; two resolutions; common range of c."""
from rs import *
CS=np.arange(.4,.9,.01); TS=np.geomspace(20,20000,70); B,S=bgrun(TAGS[0],128,Tend=7.8)
for M,d,st in ((64,20,.05),(96,44,.1)):
    R={}
    for T in np.arange(4.0,5.72,st):
        K=kit(B,S,T,M); h1=-state(B,S,K['T']+HE,M)[1]
        for n,w in {'author':W,'x(1-x)':YQ*(1-YQ)}.items(): R.setdefault(n,[]).append([r[0] for r in cone(*setup(K['o'],K['P'],K['h'],h1,d,w)[:3],CS,TS)])
    for n,r in R.items(): m=np.array(r).min(0); j=m.argmax(); ok=CS[m>0]; print('M %d deg %d phases %d %-8s worst-case margin %+.4f at c=%.2f, c valid at all phases: %s'%(M,d,len(r),n,m[j],CS[j],'[%.2f, %.2f]'%(ok[0],ok[-1]) if len(ok) else 'none'),flush=True)
