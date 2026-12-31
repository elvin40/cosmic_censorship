"""one consistent reference ray C through all three stages; field h(T,x), T=-log(u*-u) in stage-2 physical units shifted; saves field_<N>.npz.  args N [du*]"""
import os,sys; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__))+'/w'); sys.path.insert(0,'.')
from stage import *; import zoomC as Zc; from jumpC import sched
N3=int(sys.argv[1]); XS=np.linspace(0,1.25,251)
s2=dict(np.load('s2.npz'));s3=dict(np.load('s3.npz')); ch=dict(np.load('../chain.npz'))
F3=Fam2('s3.npz',N3); d=min((q for q in map(json.loads,open('s3e.jsonl' if N3==1500 else 's3f.jsonl')) if q['N']==N3),key=lambda d:abs(d['gap'])); F3.sched(d['lo']['b'],d['c'],4.5); q3=F3.tune(d['hi']['b'],d['c'],d['hi']['a'],1e-9)
F2=Fam2('s2.npz',1500); d2=min(map(json.loads,open('s2e.jsonl')),key=lambda d:abs(d['c']-.0429796)); F2.sched(d2['lo']['b'],d2['c'],4.5); q2=F2.tune(d2['hi']['b'],d2['c'],d2['hi']['a'],1e-9)
r1=Zc.rgrid(1500); th1=sched(r1,-5.96e-5,1e-4); F1=Zc.Fam(r1,th1); d1=min(map(json.loads,open('j5.jsonl')),key=lambda d:abs(d['c']-7.1e-5)); q1=F1.tune(d1['hi']['b'],d1['c'],d1['hi']['a'],1e-9)
UF=float(sys.argv[2]) if len(sys.argv)>2 else {1500:.5059824398920787+1.826e-7,3000:.5059833676705808+1.824e-7}[N3]   # fitted u* in stage-2 units (extr.py)
u3=(UF-ch['u02'])/ch['rC2']; u1=ch['u01']+ch['rC1']*UF
Tz=-np.log(float(ch['rC1']))                     # T(stage 1 units) = -log(u*-u_1)
def snaps(r,h,th,us,scale,T):
    """slices at T; scale: length of this stage in stage-1 units"""
    o=run(r,h,us-np.exp(-T)/scale,.9,True,1.,th); H=o[3]; out=[]
    for i,S in enumerate(o[4]):
        m=np.isfinite(S[0]);R,y=S[0][m],S[1][m];n=len(R)
        if n<60: break
        j=np.argmax(H[:,0]>=us-np.exp(-T[i])/scale); out.append((-np.log((us-H[j,0])*scale),R,y,n))
    return out,H
sc3=float(ch['rC1']*ch['rC2']); T3=np.arange(10.35,19.3,.02); S3,H3=snaps(F3.r,F3.h(q3['a'],q3['b'],q3['c']),F3.th,u3,sc3,T3)
k=np.interp(u3,H3[:,0],H3[:,4]); v3=np.interp(k,np.arange(1,N3+1),F3.r); print('C label in stage 3 (x of stage slice): %.5f  (index %.2f of %d)'%(v3,k,N3))
sc2=float(ch['rC1']); T2=np.arange(6.55,13.,.02); S2,H2=snaps(F2.r,F2.h(q2['a'],q2['b'],q2['c']),F2.th,UF,sc2,T2)
# label of C in stage 2: ray that has r=v3*rC2 at u=u02
o=run(F2.r,F2.h(q2['a'],q2['b'],q2['c']),np.array([float(ch['u02'])-1e-12]),.9,True,1.,F2.th); R=o[4][0][0];m=np.isfinite(R);nl=(~m).sum(); k2=nl+np.interp(v3*float(ch['rC2']),R[m],np.arange(1,m.sum()+1)); v2=np.interp(k2,np.arange(1,1501),F2.r)
T1=np.arange(1.6,9.6,.02); S1,H1=snaps(r1,F1.h(q1['a'],q1['b'],q1['c']),th1,u1,1.,T1)
o=run(r1,F1.h(q1['a'],q1['b'],q1['c']),np.array([float(ch['u01'])-1e-12]),.9,True,1.,th1); R=o[4][0][0];m=np.isfinite(R);nl=(~m).sum(); k1=nl+np.interp(v2*float(ch['rC1']),R[m],np.arange(1,m.sum()+1))
print('C: stage 2 index %.2f (own count at u*: %.2f), stage 1 index %.2f (own %.2f)'%(k2,np.interp(UF,H2[:,0],H2[:,4]),k1,np.interp(u1,H1[:,0],H1[:,4])))
def field(S,k,Ntot,scale):
    T=[];t=[];Y=[]
    for Ti,R,y,n in S:
        kc=k-(Ntot-n)
        if kc<30: break
        if T and Ti-T[-1]<.004: continue
        rC=np.interp(kc,np.arange(1,n+1),R); p=np.polyfit(R[2:10],y[2:10],2)   # center value from 8 rays: suppresses the noise of the first two rays
        x=np.r_[0,R]/rC; s=CubicSpline(np.r_[0,x[5:]],np.r_[p[2],y[4:]]); T.append(Ti);t.append(-np.log(rC*scale));Y.append(s(np.minimum(XS,x[-1])))
    return np.array(T),np.array(t),np.array(Y)
H0=3.838
def rad(S,kf,N,scale):                               # -log r_C only
    T=[];t=[]
    for Ti,R,y,n in S:
        kc=kf-(N-n)
        if kc<20: break
        if T and Ti-T[-1]<.004: continue
        T.append(Ti);t.append(-np.log(np.interp(kc,np.arange(1,n+1),R)*scale))
    return CubicSpline(T,t),T[0],T[-1]
def lab2(v3):
    R=OA[4][0][0];m=np.isfinite(R);nl=(~m).sum();k2=nl+np.interp(v3*float(ch['rC2']),R[m],np.arange(1,m.sum()+1));v2=np.interp(k2,np.arange(1,1501),F2.r);R=o[4][0][0];m=np.isfinite(R);nl=(~m).sum();return k2,nl+np.interp(v2*float(ch['rC1']),R[m],np.arange(1,m.sum()+1))
OA=run(F2.r,F2.h(q2['a'],q2['b'],q2['c']),np.array([float(ch['u02'])-1e-12]),.9,True,1.,F2.th)
B=None; Tb=16.2
for v in np.arange(.90,1.10,.0005):
    kk=np.interp(v,F3.r,np.arange(1,N3+1)); p,a,b=rad(S3,kk,N3,sc3)
    if b<Tb: continue
    s_=np.arange(10.4,Tb-H0,.02); d_=p(s_+H0)-p(s_)-H0; e=np.sqrt(np.mean(d_**2))
    if B is None or e<B[0]: B=(e,v,kk,d_.mean(),d_.std())
e,v3,k,dm,ds=B; k2,k1=lab2(v3); print('C chosen from r_C alone: v3 %.4f  t(T+H)-t(T)-H: rms %.4f mean %.4f std %.4f; stage 2 index %.1f stage 1 index %.1f'%(v3,e,dm,ds,k2,k1))
D={}
for nm,a in (('1',(S1,k1,len(r1),1.)),('2',(S2,k2,1500,sc2)),('3',(S3,k,N3,sc3))): D['T'+nm],D['t'+nm],D['Y'+nm]=field(*a); print('stage',nm,'T',D['T'+nm][0],D['T'+nm][-1],'t',D['t'+nm][0],D['t'+nm][-1])
np.savez('../field_%d%s.npz'%(N3,'' if len(sys.argv)<3 else '_x'),x=XS,**D)
