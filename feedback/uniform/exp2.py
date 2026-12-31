"""second pass: resolved settings. L>=2.1 P (needed by the tail continuation in slice_), longer burn-in for weak fields, fine grid for fields that contain the second solution."""
import sys; from fields import *; from multiprocessing import Pool
FN='exp2.jsonl'
J=[]
S=dict(d=.0125,X=8.,dT=.02)
for w in ('a','b','ab','aab','abb','aabb','abaab','aaaab','aaabbb','bbbba','abaababa'): J.append(('word '+w,('word',w),S))
for A_,b in ((1.5,.5),(.8,.5)):
    for p,q in ((2,1),(3,2),(5,3),(8,5),(13,8),(21,13)): J.append(('2freq A=%g p/q=%d/%d'%(A_,p,q),('twofreq',A_,b,p,q),dict(d=.04 if q>8 else .025,X=12.,dT=.05,burn=30.,nn=140 if q>8 else 200)))
for A_,f in [(1.,x) for x in (1,2,3,4)]+[(2.2,x) for x in (1,2,3,4,6,8,12)]: J.append(('slow A=%g f=%g'%(A_,f),('slow',A_,f),dict(d=.05,X=20.,dT=.05,burn=60.,nn=140 if f>8 else 200,bf=.8)))
for K in (.2,1/3,.576):
    for P in (7,14,21,28,42): J.append(('tri k2=%.3f P=%g'%(K,P),('tri',K**.5,P),dict(d=.05,X=16.,dT=.05,burn=50.,nn=140 if P>30 else 200,bf=.8)))
for s,A_ in ((1,2.),(2,2.)):
    for n in (3,5,8,11,14): J.append(('window seed=%d A=%g n=%d'%(s,A_,n),('window',s,A_,n),dict(d=.04,X=14.,dT=.05,burn=50.,nn=140 if n>8 else 200,bf=.8)))
def job(q):
    nm,a,k=q; k=dict(k); nn=k.pop('nn',200)
    try:
        c,P,dr=globals()[a[0]](*a[1:],nn=nn) if a[0]!='tri' else tri(a[1],a[2],nn=nn)
        dT=k.pop('dT'); X=k.pop('X'); d=k.pop('d'); b=B2(c,P,X=X,d=d,L=max(50.,2.1*P),dT=dT)
        if not b.ok: return dict(name=nm,ok=False)
        r,rec,z=lyap(b,maxper=12,**k); dt=dict(name=nm,ok=True,P=round(P,3),d=d,X=X,M=round(float(np.ptp(c)/2),3),RC=round(float(b.RC),3),mu=round(float(b.mu),4),xmin=round(float(b.xmin),1),r=np.round(r,4).tolist(),win={str(T):round(winmin(rec,P,T),3) for T in (1.72,3.45,6.9,13.8) if T<=P*1.01},**{q:np.round(v,4).tolist() for q,v in z.items()}); return dt
    except Exception as e: return dict(name=nm,ok=False,err=repr(e)[:150])
if __name__=='__main__':
    done={json.loads(l)['name'] for l in open(FN)} if os.path.exists(FN) else set()
    with Pool(5) as p, open(FN,'a') as f:
        for r in p.imap_unordered(job,[j for j in J if j[0] not in done],1): f.write(json.dumps(r)+'\n'); f.flush()
