"""Tables from res/*.npz. Increase = count at tolerance t (1e-2 or 1e-3) at a later time larger than the count at tolerance 1e-6 at an earlier time (one-sided, so noise at 1e-6 hides increases and creates none)."""
import numpy as np,sys,os; D=os.path.dirname(os.path.abspath(__file__)); W=['center','C','interior','center+C']
ALL=sys.argv[1:] or [n[:-4] for n in sorted(os.listdir(D+'/res')) if n.endswith('.npz')]
T={}
for nm in ALL:
    z=np.load(D+'/res/%s.npz'%nm); r=z['rec']; vs=list(z['vs']); T[nm]=(z,r,vs)
    print('\n%s rates %s'%(nm,np.round(z['rates'][:4],3)))
    print('  %-24s| data with an increase, share: tol 1e-2, 1e-3 | first new zero: center / C / interior | interior births: x/x_f(theta) within factor 1.5; median x | mode1 count range; V count range (tol 1e-3)'%'variable')
    for i,v in enumerate(vs):
        q=r[r[:,2]==i]; b=q[:,4]>=0; w=q[b,8]; n=[(w==k).sum() for k in range(4)]; I=b&(q[:,8]==2); j=((q[I,7]-1)%120+1).astype(int); xf=z['xf'][j]; rat=q[I,9]/xf; near=np.nanmean((rat>1/1.5)&(rat<1.5)) if I.any() else np.nan; P=z['PZ1'][i][:,1]; nv=[k for k in vs if 'mod V' not in k]; Q=z['PZV'][nv.index(v)][:,1] if v in nv else None
        print('  %-24s| %.2f %.2f | %3d %3d %3d %3d | %.2f; %.2f | %d-%d; %s'%(v,(q[:,3]>=0).mean(),b.mean(),*n,near,np.nanmedian(q[I,9]) if I.any() else np.nan,P.min(),P.max(),'%d-%d'%(Q.min(),Q.max()) if Q is not None else ''))
    # smooth class only and one-signed p
    nms=list(z['names'])
# two grids
print('\nAgreement of the two grids: share of (datum, variable) pairs with the same answer at tolerance 1e-3; same first-birth place')
for a in ALL:
    if a[2] =='A':
        pr=[b for b in ALL if b[:2]==a[:2] and b[3:]==a[3:] and b[2] in 'BC' and b!=a]
    elif a[3:4]=='A': pr=[b for b in ALL if b[:3]==a[:3] and b[4:]==a[4:] and b[3]=='B']
    elif '_f_' in a: pr=[b for b in ALL if b==a.replace('_f_','_')]
    else: pr=[]
    for b in pr:
        k=lambda r:{(p,q,v):(x>=0,w) for p,q,v,_,x,w in r[:,[0,1,2,3,4,8]]}; A,B=k(T[a][1]),k(T[b][1]); s=[A[i][0]==B[i][0] for i in A]; bt=[A[i][1]==B[i][1] for i in A if A[i][0] and B[i][0]]; print('  ',a,b,'%.3f %.3f'%(np.mean(s),np.mean(bt)))
