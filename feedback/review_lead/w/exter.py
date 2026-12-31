"""exterior near the end point: max mu over a half period at fixed x=r/r_C, for the dispersing neighbor; mu after u_p"""
from field4 import *
f,out,c,N=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); d=min((q for q in map(json.loads,open(out)) if q['N']==N),key=lambda d:abs(d['c']-c)); F_=Fam2(f,N); th=F_.sched(d['lo']['b'],d['c'],4.5); q=F_.tune(d['lo']['b'],d['c'],d['lo']['a'],1e-9); up=(d['lo']['us']+d['hi']['us'])/2; off=F_.T0+np.log(F_.us)
a=q['a']-1e-17; T=np.arange(11,17.1,.05); snap=np.r_[up-np.exp(-(T-off)),up+np.array([1e-5,1e-4,1e-3,1e-2,.05,.1])]; o=run(F_.r,F_.h(a,d['lo']['b'],d['c']),snap,.9,True,1.,th); H=o[3]; print('code',o[0],'max mu whole run',H[:,2].max(),'max mu after u_p',H[H[:,0]>up,2].max()); k=np.interp(.97,F_.r,np.arange(1,N+1)); xs=np.array([.05,.1,.3,.6,1,1.2,1.5,2,3,5,8,12,20,30,60,120]); M={}
g=np.empty(N);gb=np.empty(N);ph=np.empty(N)
for j,S in enumerate(o[4]):
    m=np.isfinite(S[0]);R,h=S[0][m],S[1][m];n=len(R)
    if n<10: break
    mm,im,h0=geom(R,h,n,ph,g,gb); mu=1-gb[:n]/g[:n]
    if j<len(T): rC=np.interp(k-(N-n),np.arange(1,n+1),R); M[T[j]]=np.interp(np.log(xs),np.log(R/rC),mu,right=np.nan)
    else: print('u-u_p %.0e max mu %.3f at r %.2e; gb outer %.2f'%(snap[j]-up,mm,R[im],gb[n-1]))
for w0 in (11.,12.,13.): A=np.array([M[t] for t in T if w0<=t<w0+3.84]); print('window',w0,'max mu at x:',dict(zip(xs,np.round(A.max(0),3))),'\n    mean a/(cone x=1)',np.mean([v[4]/(1-v[4]) for v in A]))
