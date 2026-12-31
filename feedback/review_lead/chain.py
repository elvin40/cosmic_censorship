"""rerun of the three stages; identify which runs made s2.npz and s3.npz; one u axis for all stages; saves chain.npz"""
import os,sys; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__))+'/w'); sys.path.insert(0,'.')
from stage import *; import zoomC as Zc
from jumpC import sched
s2=dict(np.load('s2.npz'));s3=dict(np.load('s3.npz'))
r1=Zc.rgrid(1500); th1=sched(r1,-5.96e-5,1e-4); F1=Zc.Fam(r1,th1)
def slic(H,S,r,up,uu,T0loc):
    m=np.isfinite(S[0]);R,h=S[0][m],S[1][m];n=len(R);kC=np.interp(up,H[:,0],H[:,4])-(len(r)-n);rC=np.interp(kC,np.arange(1,n+1),R);u0=H[np.argmax(H[:,0]>=uu),0];return R,h,rC,u0
print('s2: T0',s2['T0'],'us',s2['us'],'rC',s2['rC'],'phi_c',s2['h'][0]); best=None
for d in map(json.loads,open('j5.jsonl')):
  vs=(d['lo']['v']+d['hi']['v'])/2
  for k in ('lo','hi'):
    q=F1.tune(d[k]['b'],d['c'],d[k]['a'],1e-9);us=(d['lo']['us']+d['hi']['us'])/2;uu=us-np.exp(-float(s2['T0']));o=run(r1,F1.h(q['a'],q['b'],q['c']),np.array([uu]),.9,True,1.,th1);R,h,rC,u0=slic(o[3],o[4][0],r1,us,uu,0);rC=np.interp(np.interp(vs,r1,np.arange(len(r1)))-(len(r1)-len(R)),np.arange(len(R)),R);e=abs((us-u0)/rC-s2['us'])+abs(rC/s2['rC']-1)+abs(h[0]-s2['h'][1])
    if best is None or e<best[0]: best=(e,d['c'],k,us,u0,rC,o[3],q)
print('stage 1 source: mismatch %.1e c %g %s'%best[:3],'u*',best[3]); B1=best
b2=None
F2=Fam2('s2.npz',1500)
for d in map(json.loads,open('s2e.jsonl')):
  if abs(d['c']-.0428)>4e-4: continue
  F2.th=np.empty(0); F2.sched(d['lo']['b'],d['c'],4.5); off=F2.T0+np.log(F2.us)
  for k in ('lo','hi'):
    q=F2.tune(d[k]['b'],d['c'],d[k]['a'],1e-9);us=(d['lo']['us']+d['hi']['us'])/2;uu=us-np.exp(-(float(s3['T0'])-off));o=run(F2.r,F2.h(q['a'],q['b'],q['c']),np.array([uu]),.9,True,1.,F2.th);R,h,rC,u0=slic(o[3],o[4][0],F2.r,us,uu,0);e=abs((us-u0)/rC-s3['us'])+abs(rC/s3['rC']-1)+abs(h[0]-s3['h'][1])
    if b2 is None or e<b2[0]: b2=(e,d['c'],k,us,u0,rC,o[3],q)
print('stage 2 source: mismatch %.1e c %g %s'%b2[:3],'u*',b2[3])
R={}
for f,N in (('s3e.jsonl',1500),('s3f.jsonl',3000)):
  d=min((q for q in map(json.loads,open(f)) if q['N']==N),key=lambda d:abs(d['gap'])); F3=Fam2('s3.npz',N); F3.sched(d['lo']['b'],d['c'],4.5)
  for k in ('lo','hi'): q=F3.tune(d[k]['b'],d['c'],d[k]['a'],1e-9); R[N,k]=q['o'][3][:,:3]; print('stage 3',N,k,'c',d['c'],'us',d['lo']['us'],d['hi']['us'],'a rerun-file %.1e'%(q['a']-d[k]['a']),summ(q,F3.T0+np.log(F3.us))[:150])
# physical u of stage 1: u; of stage 2: u0_1+rC_1*u2 ; stage 3: u0_2+rC_2*u3 in stage-2 units
np.savez('../chain.npz',H1=B1[6][:,:3],u01=B1[4],rC1=B1[5],us1=B1[3],H2=b2[6][:,:3],u02=b2[4],rC2=b2[5],us2=b2[3],**{'H3_%d_%s'%k:v for k,v in R.items()})
