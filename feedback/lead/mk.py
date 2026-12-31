"""next stage slice: mk.py slice.npz jumps.jsonl c lo|hi T0 out.npz N"""
from stage import *
a=sys.argv; f,out,c,k,T0,of,N=a[1],a[2],float(a[3]),a[4],float(a[5]),a[6],int(a[7])
d=min((json.loads(l) for l in open(out)),key=lambda d:abs(d['c']-c)); F_=Fam2(f,N); th=F_.sched(d['lo']['b'],d['c'],4.5); q=F_.tune(d[k]['b'],d['c'],d[k]['a'],1e-9); off=F_.T0+np.log(F_.us); up=(d['lo']['us']+d['hi']['us'])/2; print('rerun',summ(q,off))
o=run(F_.r,F_.h(q['a'],q['b'],q['c']),np.array([up-np.exp(-(T0-off))]),.9,True,1.,th); H=o[3]; S=o[4][0]; m=np.isfinite(S[0]); R,h=S[0][m],S[1][m]; n=len(R); kC=np.interp(up,H[:,0],H[:,4])-(len(F_.r)-n); rC=np.interp(kC,np.arange(1,n+1),R); u0=H[np.argmax(H[:,0]>=up-np.exp(-(T0-off))),0]
x=np.r_[0,R/rC]; y=np.r_[h[0]+(h[0]-h[1])*R[0]/(R[1]-R[0]),h]; np.savez(of,x=x,h=y,rC=rC,us=(up-u0)/rC,T0=T0); print('rays inside C',int(kC),'x max',x[-1],'(u*-u)/rC',(up-u0)/rC,'phi_c',y[0])
