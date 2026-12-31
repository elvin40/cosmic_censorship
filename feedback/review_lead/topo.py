import os,sys; sys.dont_write_bytecode=True; os.chdir(os.path.dirname(os.path.abspath(__file__))+'/w'); sys.path.insert(0,'.')
from ev4 import *
# (A) threshold at the cut v1 with finite radius: data concentrated at the outer end
r=np.arange(1,1201)/1200.; f=lambda A:run(r,A*np.exp(-((r-1)/.15)**2),NS,.98,True); lo,hi=.1,10.; 
while f(lo)[0]==1: lo/=2
A=lo
while f(A)[0]!=1: A*=1.05
lo,hi=A/1.05,A
for _ in range(45):
    m=(lo+hi)/2
    if f(m)[0]==1: hi=m
    else: lo=m
    if _%9==8: a,b=f(lo),f(hi); print('A %.12f'%hi,'above: r of the maximum of mu %.4f, rays lost %d of 1200, u %.3f | below: max mu %.3f, end u %.3f'%(b[3][-1,3],b[2],b[1],a[3][:,2].max(),a[1]))
# (B) dispersal side of a near-critical event of the known solution: max mu after the last echo
for c in ((1.,0,0),(0.,1.,0),pt(2.5,1.)):
    q=crit(np.array(c,float),2000); H=q['a'][3]; us=q['us']; 
    for d in (1e-13,1e-10,1e-7,1e-4):
        o=run(q['r'],data(q['c'],q['lo']*(1-d),q['r']),NS); H=o[3]; e=extrema(H[:,0],H[:,1]); j=H[:,2]>.5; k=np.flatnonzero(j)[-1]; print(np.round(c,3),'1-A/A*=%.0e code %d'%(d,o[0]),'u*%.4f'%us,'last time with mu>.5: u*-u=%.1e'%(us-H[k,0]),'max mu later than that by factor 3 in |u-u*|: %.3f'%(H[H[:,0]>us+3*abs(us-H[k,0]),2].max() if (H[:,0]>us+3*abs(us-H[k,0])).any() else np.nan),flush=True)
